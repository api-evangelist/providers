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
    agentic_commerce: platform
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
    markdown_negotiation: true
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
  score: 1.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/paxlabs/llms/paxlabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paxlabs-llms.txt
- group: agent
  href: https://artifacts.apis.io/paxlabs/well-known/paxlabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paxlabs-well-known.yml
- group: other
  href: https://artifacts.apis.io/paxlabs/hosts/paxlabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paxlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/paxlabs/vendors/paxlabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paxlabs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pax.com/policies/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.pax.com
- group: start
  title: ''
  type: Login
  url: https://www.pax.com/account/login
- group: docs
  title: ''
  type: Documentation
  url: https://help.pax.com/
- group: auth
  href: https://artifacts.apis.io/paxlabs/security/paxlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paxlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pax.com
coverage:
  checked: '2026-12-19'
  detail: GET https://api.pax.com/openapi.json returned no response, and no developer portal was found.
  evidence:
  - status: '000'
    url: https://api.pax.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: PAX Labs designs and manufactures premium vaporizer products for cannabis consumption, focusing on high-quality, consistent experiences. The company emphasizes innovation, sustainability, and community impact, partnering with organizations such as Last Prisoner Project and Weed for Warriors. PAX Labs also offers a range of accessories, pods, and edibles, and maintains a strong commitment to product safety and environmental responsibility.
layout: provider
modified: '2026-12-18'
name: PAX Labs
nav: Providers
network: true
overview: 'PAX Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cannabis, Vaporizer, Consumer Electronics, Sustainability, and Innovation.


  PAX Labs'' developer surface includes documentation and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.3
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PAX Labs Domain Security
  slug: paxlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paxlabs
tags:
- Cannabis
- Vaporizer
- Consumer Electronics
- Sustainability
- Innovation
website: https://www.pax.com
---
