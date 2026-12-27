---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.equalweb.com
  baseurl_source: declared
  description: 'EqualWeb API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: EqualWeb API
  slug: equalweb-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/equalweb/plans/equalweb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/equalweb-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/equalweb/rules/equalweb-rules.yml
  title: ''
  type: Spectral
  url: rules/equalweb-rules.yml
- group: design
  href: https://artifacts.apis.io/equalweb/json-ld/equalweb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/equalweb-context.jsonld
- group: design
  href: https://artifacts.apis.io/equalweb/vocabulary/equalweb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/equalweb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/equalweb/data-model/equalweb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/equalweb-data-model.yml
- group: auth
  href: https://artifacts.apis.io/equalweb/authentication/equalweb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/equalweb-authentication.yml
- group: design
  href: https://artifacts.apis.io/equalweb/conformance/equalweb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/equalweb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/equalweb/llms/equalweb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/equalweb-llms.txt
- group: other
  href: https://artifacts.apis.io/equalweb/hosts/equalweb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/equalweb-hosts.yml
- group: other
  href: https://artifacts.apis.io/equalweb/vendors/equalweb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/equalweb-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.equalweb.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.equalweb.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.equalweb.com/platform/pdf_tools/pricing.html
- group: start
  title: ''
  type: Login
  url: https://login.equalweb.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.equalweb.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.equalweb.com/platform/pdf_tools/integrations/shopify-setup.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/equalweb
- group: auth
  href: https://artifacts.apis.io/equalweb/security/equalweb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equalweb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.equalweb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.equalweb.com/platform/
- group: company
  title: ''
  type: About
  url: https://www.equalweb.com/about/security/
- group: operate
  title: ''
  type: Contact
  url: https://www.equalweb.com/platform/contact.html
created: '2026-11-15'
description: EqualWeb provides a hybrid digital accessibility platform that combines AI‑driven automation with certified IAAP/CPWA experts to help organizations achieve and maintain compliance with accessibility standards such as WCAG 2.2 AA, the ADA, Section 508, EN 301 549, the European Accessibility Act, and AODA. Founded in 2014, the service offers managed compliance, accessibility testing tools, PDF accessibility, and an accessibility widget, supporting over 100 languages and serving global brands, agencies, and governments. The platform delivers continuous monitoring, certification, and documentation to prove compliance for procurement and legal review.
image: https://www.equalweb.com/platform/assets/og/og-equalweb.jpg
json_schemas:
- name: PostV1PdfAuditRequest
  property_count: 2
  slug: equalweb-post-v1-pdf-audit-request
- name: PostV1PdfAuditResponse
  property_count: 7
  slug: equalweb-post-v1-pdf-audit-response
jsonld:
- class_count: 2
  name: Equalweb Context
  property_count: 9
  slug: equalweb-context
layout: provider
modified: '2026-11-15'
name: EqualWeb
nav: Providers
network: true
overview: 'EqualWeb is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accessibility, Artificial Intelligence, Compliance, and Software-as-a-Service.


  The EqualWeb catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EqualWeb''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: EqualWeb Plans Pricing
  plan_count: 5
  slug: equalweb-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: EqualWeb API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: equalweb-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 36.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.5
  coverage:
    artifact_dirs: 21
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 25.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EqualWeb Authentication
  slug: equalweb-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: EqualWeb Domain Security
  slug: equalweb-domain-security
  summary_line: TLSv1.3 · HSTS
slug: equalweb
tags:
- Company
- Accessibility
- Artificial Intelligence
- Compliance
- Software-as-a-Service
website: https://www.equalweb.com/
---
