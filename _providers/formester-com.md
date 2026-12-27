---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.formester.com
  baseurl_source: declared
  description: 'Formester API as documented publicly: 30 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Formester API
  slug: formester-com-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/formester-com/plans/formester-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formester-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formester-com/rules/formester-com-rules.yml
  title: ''
  type: Spectral
  url: rules/formester-com-rules.yml
- group: design
  href: https://artifacts.apis.io/formester-com/json-ld/formester-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formester-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/formester-com/vocabulary/formester-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formester-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/formester-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/formester-com/data-model/formester-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formester-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://formester.com/security/
- group: auth
  href: https://artifacts.apis.io/formester-com/authentication/formester-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formester-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/formester-com/conformance/formester-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formester-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formester-com/well-known/formester-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formester-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/formester-com/hosts/formester-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formester-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/formester-com/vendors/formester-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formester-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://formester.com/integrations/webhook/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formester.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://help.formester.com/en/
- group: auth
  title: ''
  type: Security
  url: https://formester.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formester.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://formester.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://formester.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.formester.com/en/article/mondaycom-integration-setup-guide-12x8gbc/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.formester.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/formester
- group: auth
  href: https://artifacts.apis.io/formester-com/security/formester-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/formester-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/formester-com/security/formester-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/formester-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/formester-com/security/formester-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formester-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formester.com
coverage:
  checked: '2026-11-08'
  detail: API reference page is a JavaScript-rendered HTML site with no machine-readable spec.
  evidence:
  - status: 200
    url: https://docs.formester.com/formester-api.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Formester provides a free online form builder designed for business workflows, enabling users to create AI‑enhanced forms, collect unlimited responses, and automate processes such as approvals, payments, and PDF generation without requiring code or a credit card. The platform focuses on streamlining intake and workflow automation for enterprises.
image: https://formester-strapi.s3.ap-south-1.amazonaws.com/formester_logo_meta_image_68c8b28e07.png
json_schemas:
- name: GetApiV2FormsFormuuidPrefillsResponse
  property_count: 9
  slug: formester-com-get-api-v2-forms-formuuid-prefills-response
- name: GetApiV2FormsFormuuidUniqueLinksIdResponse
  property_count: 9
  slug: formester-com-get-api-v2-forms-formuuid-unique-links-id-response
- name: GetApiV2FormsFormuuidUniqueLinksResponse
  property_count: 14
  slug: formester-com-get-api-v2-forms-formuuid-unique-links-response
- name: GetApiV2FormsIdResponse
  property_count: 10
  slug: formester-com-get-api-v2-forms-id-response
- name: GetFormsFormuuidUniqueLinksIdResponse
  property_count: 9
  slug: formester-com-get-forms-formuuid-unique-links-id-response
- name: PatchApiV2FormsFormuuidUniqueLinksIdResponse
  property_count: 8
  slug: formester-com-patch-api-v2-forms-formuuid-unique-links-id-response
jsonld:
- class_count: 35
  name: Formester Com Context
  property_count: 41
  slug: formester-com-context
layout: provider
modified: '2026-11-08'
name: Formester
nav: Providers
network: true
overview: 'Formester is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Form Builder, Workflow Automation, No-Code, AI-enhanced, and Free.


  The Formester catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Formester''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Formester Plans Pricing
  plan_count: 6
  slug: formester-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Formester API Rules
  rule_count: 40
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 2
  slug: formester-com-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 31.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 26.5
    developer_ergonomics: 43.5
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formester-com/formester-com-2026-12-08T210502.png
security:
- kind: authentication
  name: Formester Authentication
  slug: formester-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Formester Domain Security
  slug: formester-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Formester Vulnerability Disclosure
  slug: formester-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Formester Trust Center
  slug: formester-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: formester-com
tags:
- Form Builder
- Workflow Automation
- No-Code
- AI-enhanced
- Free
website: https://formester.com
---
