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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/cardinalityai/hosts/cardinalityai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardinalityai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cardyai.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cardyai.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.cardyai.com/news
- group: auth
  href: https://artifacts.apis.io/cardinalityai/security/cardinalityai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardinalityai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cardyai.com
- group: commercial
  href: https://artifacts.apis.io/cardinalityai/terms/cardinalityai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cardinalityai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cardinalityai/privacy/cardinalityai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardinalityai-privacy-policy.yml
coverage:
  checked: '2026-10-07'
  detail: Homepage is a JavaScript‑rendered Angular app with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://www.cardyai.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-07'
description: Cardinalityai provides AI‑powered case management SaaS solutions for government agencies, nonprofits, and health plans. Their platform modernizes social services workflows, offering modular low‑code tools, rules engines, and integrated APIs to improve citizen outcomes, reduce fraud, and accelerate implementation across multiple states.
image: https://www.cardyai.com/assets/images/OG_cardy.png
layout: provider
modified: '2026-10-07'
name: Cardinalityai
nav: Providers
network: true
overview: Cardinalityai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Software-as-a-Service, Case Management, and Government.
random_paper: 14
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.65
      facet: regulatory
      mean: 13.3
      score: 9.0
      weight: 0.15
    base: 10.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cardinalityai/cardinalityai-2026-11-03T123314.png
security:
- kind: domain-security
  name: Cardinalityai Domain Security
  slug: cardinalityai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cardinalityai
tags:
- Company
- Artificial Intelligence
- Software-as-a-Service
- Case Management
- Government
website: https://www.cardyai.com
---
