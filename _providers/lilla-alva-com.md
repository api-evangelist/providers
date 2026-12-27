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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 7.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Lilla Älva Agentic Access
  operation_count: 1
  slug: lilla-alva-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public availability API for Lilla Älva, a holiday cabin in Sweden. Returns the date ranges that are UNAVAILABLE (already booked or blocked), from today forward.
  name: Lilla Älva Availability API
  slug: lva-availability
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/lilla-alva-com/agentic-access/lilla-alva-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lilla-alva-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lilla-alva-com/rules/lilla-alva-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lilla-alva-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lilla-alva-com/conformance/lilla-alva-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lilla-alva-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lilla-alva-com/llms/lilla-alva-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lilla-alva-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lilla-alva-com/well-known/lilla-alva-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lilla-alva-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lilla-alva-com/hosts/lilla-alva-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lilla-alva-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lilla-alva-com/vendors/lilla-alva-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lilla-alva-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lilla-alva-com/security/lilla-alva-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lilla-alva-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lilla-alva.com/
- group: company
  title: ''
  type: Blog
  url: https://lilla-alva.com/en/blog
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lilla-alva.com/.well-known/agent-skills/index.json
created: '2026-11-15'
description: Lilla Älva offers a Swedish countryside home rental experience in Värmland, providing a traditional falu‑red cottage with modern comforts such as a wood‑fired hot tub, fast Starlink Wi‑Fi, and fully equipped kitchen. Guests can enjoy forest trails, river sounds, and occasional northern lights, making it ideal for families, couples, and nature lovers seeking a peaceful retreat.
image: https://lilla-alva.com/og-image.jpg
layout: provider
modified: '2026-11-15'
name: Lilla Älva
nav: Providers
network: true
overview: 'Lilla Älva is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Vacation Rentals, Sweden, Countryside, Family Friendly, and Nature.


  The Lilla Älva catalog on APIs.io includes 1 Spectral governance ruleset.


  Lilla Älva''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Lilla Älva API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: lilla-alva-com-rules
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 12.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lilla-alva-com/lilla-alva-com-2026-12-08T224728.png
security:
- kind: domain-security
  name: Lilla Älva Domain Security
  slug: lilla-alva-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lilla-alva-com
tags:
- Vacation Rentals
- Sweden
- Countryside
- Family Friendly
- Nature
website: https://lilla-alva.com/
---
