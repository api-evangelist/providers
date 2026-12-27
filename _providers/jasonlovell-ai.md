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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/jasonlovell-ai/llms/jasonlovell-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jasonlovell-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/jasonlovell-ai/hosts/jasonlovell-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jasonlovell-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/jasonlovell-ai/vendors/jasonlovell-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jasonlovell-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jasonlovell-ai/security/jasonlovell-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jasonlovell-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jasonlovell.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jlov7
- group: company
  title: ''
  type: LinkedInProfile
  url: https://www.linkedin.com/in/jalovell/
coverage:
  checked: '2026-11-13'
  detail: The provider's website offers no machine‑readable API specifications despite having a developer presence.
  evidence:
  - status: 200
    url: https://jasonlovell.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jason Lovell is a frontier AI researcher and engineer who builds experimental AI systems and studies model behavior. Based in Austin, Texas, he publishes research, open‑source tools, and interactive projects exploring AI safety, interpretability, and agent‑ready applications. The site showcases studies, code repositories, and a portfolio of AI‑driven experiments and prototypes.
image: https://jasonlovell.ai/opengraph-image?acb5baaa76ffe7d9
layout: provider
modified: '2026-11-12'
name: Jason Lovell
nav: Providers
network: true
overview: Jason Lovell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Research, Engineering, Open Source, and Frontier AI.
random_paper: 0
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.37
      facet: regulatory
      mean: 17.9
      score: 2.1
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jasonlovell-ai/jasonlovell-ai-2026-12-08T221619.png
security:
- kind: domain-security
  name: Jason Lovell Domain Security
  slug: jasonlovell-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: jasonlovell-ai
tags:
- Artificial Intelligence
- Research
- Engineering
- Open Source
- Frontier AI
- Company
website: https://jasonlovell.ai/
---
