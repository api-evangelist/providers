---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/audion/hosts/audion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audion-hosts.yml
- group: other
  href: https://artifacts.apis.io/audion/vendors/audion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audion-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.audion.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.audion.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.audion.com/news
- group: start
  title: ''
  type: Login
  url: https://www.audion.com/login
- group: auth
  href: https://artifacts.apis.io/audion/security/audion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.audion.com
- group: commercial
  href: https://artifacts.apis.io/audion/terms/audion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/audion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/audion/privacy/audion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/audion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/audion/eligibility/audion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/audion-eligibility.yml
coverage:
  checked: 2026-09-26
  detail: No OpenAPI or other machine-readable contract found at api.audion.com or portal.audion.com.
  evidence:
  - status: 0
    url: https://api.audion.com/openapi.json
  - status: 302
    url: https://portal.audion.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Audion Packaging Machines, founded in 1947, designs and manufactures innovative packaging solutions for healthcare, food, industry and e‑commerce sectors. Their product range includes automatic baggers, industrial bag sealers and sustainable packaging technologies, emphasizing automation, digital integration and net‑zero operations. Audion serves a global customer base with a focus on quality, reliability and environmental responsibility.
image: https://www.audion.com/images/favicon.svg
layout: provider
modified: '2026-09-26'
name: Audion
nav: Providers
network: true
overview: Audion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Packaging, Manufacturing, Automation, and Sustainability.
random_paper: 0
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/audion/audion-2026-10-11T100812.png
security:
- kind: domain-security
  name: Audion Domain Security
  slug: audion-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: audion
tags:
- Company
- Packaging
- Manufacturing
- Automation
- Sustainability
website: https://www.audion.com
---
