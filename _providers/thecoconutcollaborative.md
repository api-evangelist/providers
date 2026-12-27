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
  href: https://artifacts.apis.io/thecoconutcollaborative/hosts/thecoconutcollaborative-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thecoconutcollaborative-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coconutco.co.uk/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coconutco.co.uk/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/thecoconutcollaborative/security/thecoconutcollaborative-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thecoconutcollaborative-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coconutco.co.uk
coverage:
  checked: '2026-12-18'
  detail: The Coconut Collaborative website provides no API documentation and all OpenAPI discovery URLs return 404.
  evidence:
  - status: 404
    url: https://coconutco.co.uk/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-17'
description: The Coconut Collab creates hand‑picked coconut‑based products, turning fresh coconuts into creamy yoghurts, desserts and spoonable treats. Their range includes sugar‑free options and indulgent flavours, promising a moment of bliss in every spoonful. The brand emphasizes natural ingredients, sustainability and joyful experiences for everyday consumers.
image: https://coconutco.co.uk/wp-content/uploads/2024/11/Mango.webp
layout: provider
modified: '2026-12-17'
name: The Coconut Collab
nav: Providers
network: true
overview: The Coconut Collab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Yoghurts, Desserts, Drinks, Dairy-free, and Coconut products.
random_paper: 27
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Coconut Collab Domain Security
  slug: thecoconutcollaborative-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thecoconutcollaborative
tags:
- Yoghurts
- Desserts
- Drinks
- Dairy-free
- Coconut products
website: https://coconutco.co.uk
---
