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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Nexusnotes, a Substack‑hosted publication providing technical guides on multi‑agent AI systems.
  name: Nexusnotes API
  slug: nexusnotes-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/nexusnotes/hosts/nexusnotes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexusnotes-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexusnotes/vendors/nexusnotes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexusnotes-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nexusnotes/security/nexusnotes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexusnotes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nexusnotes.co
- group: company
  title: ''
  type: Blog
  url: https://www.nexusnotes.co
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://substack.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://substack.com/tos
coverage:
  checked: '2026-12-17'
  detail: Nexusnotes is a Substack‑hosted publication with no public API surface.
  evidence:
  - status: 0
    url: https://api.nexusnotes.co/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-17'
description: Nexus Notes is a Substack‑hosted publication by Alfeo Sabay that provides a curated playbook for building multi‑agent AI systems. The site offers technical guides, design patterns, and case studies on orchestrating multiple AI agents, covering topics such as vector databases, HIPAA‑compliant cloud architecture, and AI‑driven product validation. It serves developers and AI practitioners looking to implement complex, coordinated AI workflows and stay updated with the latest multi‑agent research and tools.
image: https://substackcdn.com/image/fetch/$s_!g7ea!,w_400,h_400,c_fill,f_auto,q_auto:good,fl_progressive:steep,g_auto/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5c1d6a0e-8acf-4086-8dd0-e09018927183_684x684.png
layout: provider
modified: '2026-12-17'
name: Nexusnotes
nav: Providers
network: true
overview: 'Nexusnotes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Multi-Agent, Publication, Substack, and Technical Guides.


  Nexusnotes'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.54
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nexusnotes Domain Security
  slug: nexusnotes-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nexusnotes
tags:
- Artificial Intelligence
- Multi-Agent
- Publication
- Substack
- Technical Guides
website: https://www.nexusnotes.co
---
