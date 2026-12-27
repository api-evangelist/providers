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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://theoutdoorsapp.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/theoutdoorsapp-com/llms/theoutdoorsapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theoutdoorsapp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/theoutdoorsapp-com/well-known/theoutdoorsapp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theoutdoorsapp-com-security.txt
- group: agent
  href: https://artifacts.apis.io/theoutdoorsapp-com/well-known/theoutdoorsapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theoutdoorsapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theoutdoorsapp-com/hosts/theoutdoorsapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theoutdoorsapp-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theoutdoorsapp.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theoutdoorsapp.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://theoutdoorsapp.com/login
- group: auth
  href: https://artifacts.apis.io/theoutdoorsapp-com/security/theoutdoorsapp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/theoutdoorsapp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/theoutdoorsapp-com/security/theoutdoorsapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theoutdoorsapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theoutdoorsapp.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://theoutdoorsapp.com/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: The Outdoors App provides a platform for planning and exploring outdoor adventures. Users can search and filter trails, maps, campgrounds, and parks across the United States, create custom routes, and access detailed trail data sourced from OpenStreetMap and government agencies. The service also offers mobile apps for iOS and Android, enabling on‑the‑go navigation and trip logging.
image: https://theoutdoorsapp.com/images/og/home.jpg
layout: provider
modified: '2026-11-26'
name: The Outdoors App
nav: Providers
network: true
overview: The Outdoors App is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Outdoors, Travel, Mapping, Hiking, and Camping.
random_paper: 21
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 13.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Outdoors App Domain Security
  slug: theoutdoorsapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: The Outdoors App Vulnerability Disclosure
  slug: theoutdoorsapp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: theoutdoorsapp-com
tags:
- Outdoors
- Travel
- Mapping
- Hiking
- Camping
website: https://theoutdoorsapp.com/
---
