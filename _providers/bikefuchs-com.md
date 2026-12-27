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
    consent_identity: deployed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bikefuchs-com/llms/bikefuchs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bikefuchs-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/bikefuchs-com/well-known/bikefuchs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bikefuchs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bikefuchs-com/hosts/bikefuchs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bikefuchs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bikefuchs-com/vendors/bikefuchs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bikefuchs-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bikefuchs-com/security/bikefuchs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bikefuchs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bikefuchs.com/
- group: commercial
  title: ''
  type: Legal
  url: https://bikefuchs.com/impressum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bikefuchs.com/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bikefuchs.com/nutzungsbedingungen
- group: start
  title: ''
  type: GettingStarted
  url: https://bikefuchs.com/ki
- group: commercial
  href: https://artifacts.apis.io/bikefuchs-com/terms/bikefuchs-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bikefuchs-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bikefuchs-com/privacy/bikefuchs-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bikefuchs-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bikefuchs-com/eligibility/bikefuchs-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bikefuchs-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bikefuchs-com/ai-preferences/bikefuchs-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bikefuchs-com-ai-preferences.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.bikefuchs.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Bikefuchs offers AI‑driven price comparison across 11 bike‑shop partners, optimizing shopping carts for bicycle parts, components, accessories and apparel. The service calculates the cheapest combination of shops, shows real‑time availability and includes shipping costs, helping cyclists save money and time when ordering bike‑related products.
layout: provider
modified: '2026-11-02'
name: Bikefuchs
nav: Providers
network: true
overview: 'Bikefuchs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, E-Commerce, Price Comparison, Bicycles, and Shopping.


  Bikefuchs'' developer surface includes legal docs, getting-started guide, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bikefuchs Domain Security
  slug: bikefuchs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bikefuchs-com
tags:
- Artificial Intelligence
- E-Commerce
- Price Comparison
- Bicycles
- Shopping
website: https://bikefuchs.com/
---
