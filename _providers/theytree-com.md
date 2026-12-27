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
  href: https://artifacts.apis.io/theytree-com/llms/theytree-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theytree-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/theytree-com/well-known/theytree-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theytree-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theytree-com/hosts/theytree-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theytree-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.theytree.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theytree.com/protocol/privacy.html
- group: start
  title: ''
  type: Login
  url: https://www.theytree.com/user/login/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TheYtree
- group: auth
  href: https://artifacts.apis.io/theytree-com/security/theytree-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theytree-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theytree.com/
coverage:
  checked: '2026-11-26'
  detail: No public API documentation or machine‑readable contract was found on the provider's site.
  evidence:
  - status: 404
    url: https://www.theytree.com/api
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: TheYtree is a global platform for Y‑chromosome (Y‑DNA) lineage tracing and genetic genealogy. It aggregates modern research samples, ancient DNA, and user‑submitted data to build a comprehensive paternal haplogroup tree. Users can register for free, upload their Y‑DNA markers, and view their placement within the worldwide phylogenetic tree. The service offers searchable databases of samples, detailed phylogenetic information, and tools for researchers to explore paternal ancestry without any charge.
image: https://www.theytree.com/static/images/og_home.png
layout: provider
modified: '2026-11-26'
name: TheYtree
nav: Providers
network: true
overview: 'TheYtree is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Genealogy, Genetics, DNA, Ancestry, and Open Data.


  TheYtree''s developer surface includes support and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.3
      score: 5.9
      weight: 0.15
    base: 10.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TheYtree Domain Security
  slug: theytree-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: theytree-com
tags:
- Genealogy
- Genetics
- DNA
- Ancestry
- Open Data
website: https://theytree.com/
---
