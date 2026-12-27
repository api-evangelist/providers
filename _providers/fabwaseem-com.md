---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fabwaseem-com/llms/fabwaseem-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fabwaseem-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fabwaseem-com/well-known/fabwaseem-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fabwaseem-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fabwaseem-com/hosts/fabwaseem-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fabwaseem-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fabwaseem-com/vendors/fabwaseem-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fabwaseem-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://fabwaseem.com/blog/tag/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fabwaseem
- group: auth
  href: https://artifacts.apis.io/fabwaseem-com/security/fabwaseem-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabwaseem-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fabwaseem.com/
- group: company
  title: ''
  type: Blog
  url: https://fabwaseem.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fabwaseem.com/privacy
- group: other
  href: https://artifacts.apis.io/fabwaseem-com/privacy/fabwaseem-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fabwaseem-com-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fabwaseem/agent-rules
coverage:
  checked: '2026-11-07'
  detail: The site is a personal portfolio with no API documentation or machine‑readable contract.
  evidence:
  - status: 200
    url: https://fabwaseem.com/
  reason: not-a-software-company
  state: none
created: '2026-11-07'
description: Waseem Anjum is a full‑stack and AI automation engineer based in Lahore, Pakistan. He builds AI agents, MCP servers, and modern web applications using Next.js, NestJS, TypeScript, and related technologies. His work focuses on integrating AI‑driven automation into scalable software solutions, showcasing expertise in full‑stack development and artificial intelligence.
image: https://fabwaseem.com/opengraph-image?3bbb466f3daabd0d
layout: provider
modified: '2026-11-07'
name: Waseem Anjum
nav: Providers
network: true
overview: 'Waseem Anjum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Full-Stack, Artificial Intelligence, Automation, Engineering, and Pakistan.


  Waseem Anjum''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.95
  coverage:
    artifact_dirs: 22
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - pakistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Waseem Anjum Authentication
  slug: fabwaseem-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Waseem Anjum Domain Security
  slug: fabwaseem-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fabwaseem-com
tags:
- Full-Stack
- Artificial Intelligence
- Automation
- Engineering
- Pakistan
website: https://fabwaseem.com/
---
