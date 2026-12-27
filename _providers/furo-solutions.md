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
- group: agent
  href: https://artifacts.apis.io/furo-solutions/llms/furo-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/furo-solutions-llms.txt
- group: other
  href: https://artifacts.apis.io/furo-solutions/hosts/furo-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/furo-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/furo-solutions/vendors/furo-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/furo-solutions-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://furo.solutions/privacy
- group: auth
  href: https://artifacts.apis.io/furo-solutions/security/furo-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/furo-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://furo.solutions/
coverage:
  checked: '2026-11-09'
  detail: The only OpenAPI document found (https://morfee.furo.solutions/openapi.json) describes a different product (Morfee) and does not belong to furo-solutions.
  evidence:
  - status: 200
    url: https://morfee.furo.solutions/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: furō solutions maakt ondernemers klaar voor het AI-tijdperk. Van boekhoudpakket, Excel en papier naar gestructureerde data en werkende software. Vaste prijs, 2 tot 6 weken. We bieden een compleet platform dat data verzamelt, verwerkt en visualiseert, zodat bedrijven AI kunnen inzetten zonder complexe implementaties. Onze aanpak combineert consultancy, maatwerksoftware en een vaste leveringsgarantie, waardoor klanten snel resultaten zien en hun concurrentiepositie versterken.
image: https://furo.solutions/og-image.png
layout: provider
modified: '2026-11-09'
name: furō solutions
nav: Providers
network: true
overview: furō solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Data, and Consulting.
random_paper: 17
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/furo-solutions/furo-solutions-2026-12-08T211113.png
security:
- kind: domain-security
  name: furō solutions Domain Security
  slug: furo-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: furo-solutions
tags:
- Company
- Artificial Intelligence
- Automation
- Data
- Consulting
website: https://furo.solutions/
---
