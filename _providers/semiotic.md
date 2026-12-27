---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/semiotic/plans/semiotic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/semiotic-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/semiotic/hosts/semiotic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/semiotic-hosts.yml
- group: build
  href: https://artifacts.apis.io/semiotic/integrations/semiotic-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/semiotic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/semiotic/vendors/semiotic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/semiotic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/semiotic/security/semiotic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semiotic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.semiotic.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.semiotic.com/family
- group: operate
  title: ''
  type: Support
  url: https://www.semiotic.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.semiotic.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.semiotic.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/semiotic-intelligence/
- group: other
  title: ''
  type: X
  url: https://x.com/semiotichq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.semiotic.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.semiotic.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Semiotic's terms and privacy policy describe an MCP interface for agents a subscribing organization authorizes, but no endpoint, tool list or developer documentation is published, and www.semiotic.com links no docs host, llms.txt or spec.
  evidence:
  - status: 200
    url: https://www.semiotic.com/terms
  - status: 200
    url: https://www.semiotic.com/privacy
  - status: 404
    url: https://www.semiotic.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Semiotic (Semiotic Intelligence Inc., Y Combinator Fall 2025, San Francisco) builds Lighthouse, a camera-based elder monitoring and fall-detection system for assisted-living communities and for families caring for a parent at home, with two-way audio, daily check-ins, alert escalation through a RapidSOS partnership, and an optional stick-figure privacy mode. Its terms and privacy policy describe an MCP interface that lets customer-authorized agents query recordings, but no public API, MCP endpoint or developer documentation is published.
image: https://www.semiotic.com/icon.svg
layout: provider
modified: '2026-12-23'
name: Semiotic
nav: Providers
network: true
overview: 'Semiotic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Elder Care, Fall Detection, Assisted Living, and Health Monitoring.


  Semiotic''s developer surface includes pricing, support, and 12 more developer resources.'
plans:
- name: Semiotic Plans Pricing
  plan_count: 3
  slug: semiotic-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 12.1
      score: 13.8
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Semiotic Domain Security
  slug: semiotic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: semiotic
tags:
- Company
- Elder Care
- Fall Detection
- Assisted Living
- Health Monitoring
- Computer Vision
- MCP
website: https://www.semiotic.com/
---
