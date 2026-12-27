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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.infinilearn.com/security
- group: agent
  href: https://artifacts.apis.io/infinilearn/llms/infinilearn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinilearn-llms.txt
- group: other
  href: https://artifacts.apis.io/infinilearn/hosts/infinilearn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infinilearn-hosts.yml
- group: other
  href: https://artifacts.apis.io/infinilearn/vendors/infinilearn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infinilearn-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.infinilearn.com/security
- group: company
  title: ''
  type: Blog
  url: https://www.infinilearn.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Infinilearn
- group: auth
  href: https://artifacts.apis.io/infinilearn/security/infinilearn-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/infinilearn-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/infinilearn/security/infinilearn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infinilearn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/infinilearn/security/infinilearn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinilearn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infinilearn.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://infinilearn.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Infinilearn builds a free, ad‑free fantasy RPG that turns middle‑school math practice into an engaging adventure for grades 2‑9. Founded by high‑school student Adrian Martinez, the platform offers a game world where students battle monsters by solving real math problems, while parents and teachers receive clear dashboards and data insights. The service emphasizes trust, privacy, and educational value, providing a playful learning experience without ads or hidden costs.
image: https://www.infinilearn.com/assets/share-card.png
layout: provider
modified: '2026-12-17'
name: Infinilearn
nav: Providers
network: true
overview: 'Infinilearn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Math, Classroom Tools, Parent Dashboard, Teacher Dashboard, and Homeschool.


  Infinilearn''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 15.1
      score: 19.9
      weight: 0.15
    base: 10.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Infinilearn Domain Security
  slug: infinilearn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Infinilearn Vulnerability Disclosure
  slug: infinilearn-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Infinilearn Trust Center
  slug: infinilearn-trust-center
  summary_line: SOC 2, ISO 27001
slug: infinilearn
tags:
- Math
- Classroom Tools
- Parent Dashboard
- Teacher Dashboard
- Homeschool
website: https://www.infinilearn.com
---
