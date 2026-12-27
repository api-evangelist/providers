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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dispola Agentic Access
  operation_count: 2
  slug: dispola-ca-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://dispola.ca
  baseurl_source: declared
  description: The Attributs API from Dispola — 1 operation(s) for attributs.
  name: Dispola Attributs API
  slug: dispola-ca-attributs-api
- baseURL: https://dispola.ca
  baseurl_source: declared
  description: The Places API from Dispola — 1 operation(s) for places.
  name: Dispola Places API
  slug: dispola-ca-places-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/dispola-ca/capabilities/dispola-ca-capability-edges.yml
  title: Dispola Business Capability Map
  type: CapabilityMap
  url: capabilities/dispola-ca-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dispola-ca/agentic-access/dispola-ca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dispola-ca-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dispola-ca/rules/dispola-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/dispola-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/dispola-ca/errors/dispola-ca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dispola-ca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dispola-ca/conformance/dispola-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dispola-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dispola-ca/llms/dispola-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dispola-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/dispola-ca/well-known/dispola-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dispola-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/dispola-ca/hosts/dispola-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dispola-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/dispola-ca/vendors/dispola-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dispola-ca-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://dispola.ca/llms.txt
- group: auth
  href: https://artifacts.apis.io/dispola-ca/security/dispola-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dispola-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dispola.ca
- group: docs
  title: ''
  type: Documentation
  url: https://dispola.ca/openapi.json
created: '2026-11-10'
description: Dispola provides a platform for booking open appointment slots at salons and clinics across Quebec, covering services such as massage, physiotherapy, chiropractic, nail care, eyelash and eyebrow treatments, hairdressing, and more. Users can view real‑time availability in cities like Montréal, Québec, Sherbrooke, Gatineau and other locations, and reserve appointments instantly through the web interface.
image: https://dispola.ca/og.jpg
layout: provider
modified: '2026-11-10'
name: Dispola
nav: Providers
network: true
overview: 'Dispola publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Attributs API and Places API. Tagged areas include Booking, Salon, Clinics, Quebec, and Healthcare.


  The Dispola catalog on APIs.io includes 1 Spectral governance ruleset.


  Dispola''s developer surface includes API reference, documentation, and 11 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Dispola API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: dispola-ca-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 12.1
      score: 5.5
      weight: 0.15
    base: 24.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.6
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 47.3
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Dispola Domain Security
  slug: dispola-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dispola-ca
tags:
- Booking
- Salon
- Clinics
- Quebec
- Healthcare
website: https://dispola.ca
---
