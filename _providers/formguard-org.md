---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FormGuard Agentic Access
  operation_count: 2
  slug: formguard-org-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.formguard.org
  baseurl_source: declared
  description: Check the fields of one form.
  name: FormGuard Check API
  slug: formguard-org-check-api
- baseURL: https://api.formguard.org
  baseurl_source: declared
  description: Keys for verifying the signed tokens on your server.
  name: FormGuard Verification API
  slug: formguard-org-verification-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/formguard-org/agentic-access/formguard-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formguard-org-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/formguard-org/plans/formguard-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formguard-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formguard-org/rules/formguard-org-rules.yml
  title: ''
  type: Spectral
  url: rules/formguard-org-rules.yml
- group: design
  href: https://artifacts.apis.io/formguard-org/json-ld/formguard-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formguard-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/formguard-org/vocabulary/formguard-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formguard-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/formguard-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/formguard-org/data-model/formguard-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formguard-org-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/formguard-org/formguard/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/formguard-org/errors/formguard-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/formguard-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/formguard-org/conformance/formguard-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formguard-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formguard-org/llms/formguard-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formguard-org-llms.txt
- group: auth
  href: https://artifacts.apis.io/formguard-org/well-known/formguard-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/formguard-org-security.txt
- group: agent
  href: https://artifacts.apis.io/formguard-org/well-known/formguard-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formguard-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/formguard-org/hosts/formguard-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formguard-org-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formguard.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formguard.org/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://formguard.org/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://formguard.org/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://formguard.org/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://formguard.org/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/formguard-org/security/formguard-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/formguard-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/formguard-org/security/formguard-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formguard-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formguard.org
- group: docs
  title: ''
  type: Documentation
  url: https://formguard.org/docs/api/
created: '2026-12-09'
description: FormGuard provides a free, no‑account service that validates email addresses, phone numbers, and URLs in web forms to reduce invalid submissions. It offers a browser‑based script, WordPress plugin, and SDKs, all open‑source, with a hosted check API that returns per‑field results and a signed token for server‑side verification. Rate limits protect against bulk abuse, and privacy is preserved by hashing email domains and never transmitting full addresses. The service is aimed at developers integrating form validation into sites built on platforms like WordPress, Webflow, Wix, Shopify, and custom HTML.
image: https://formguard.org/og/default.png
json_schemas:
- name: CheckRequest
  property_count: 4
  slug: formguard-org-check-request
- name: CheckResponse
  property_count: 3
  slug: formguard-org-check-response
- name: KeysDocument
  property_count: 3
  slug: formguard-org-keys-document
jsonld:
- class_count: 10
  name: Formguard Org Context
  property_count: 34
  slug: formguard-org-context
layout: provider
modified: '2026-12-09'
name: FormGuard
nav: Providers
network: true
overview: 'FormGuard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Check API and Verification API. Tagged areas include Email Verification, Phone Validation, URL Validation, Form Validation, and WordPress Plugin.


  The FormGuard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FormGuard''s developer surface includes pricing, changelog, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: FormGuard Plans Pricing
  plan_count: 1
  slug: formguard-org-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: FormGuard API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: formguard-org-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.29
  coverage:
    artifact_dirs: 19
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 67.8
    developer_ergonomics: 36.5
    discoverability: 91.1
    operational_transparency: 23.8
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: FormGuard Domain Security
  slug: formguard-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FormGuard Vulnerability Disclosure
  slug: formguard-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: check
  slug: formguard-org-check
  url: https://artifacts.apis.io/formguard-org/skills/formguard-org-check.md
slug: formguard-org
tags:
- Email Verification
- Phone Validation
- URL Validation
- Form Validation
- WordPress Plugin
- Developer Tools
- Open Source
website: https://formguard.org
---
