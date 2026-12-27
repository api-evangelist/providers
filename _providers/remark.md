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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to Remark data via GraphQL using User API Keys
  name: Remark GraphQL API
  slug: remark-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/remark/llms/remark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remark-llms.txt
- group: other
  href: https://artifacts.apis.io/remark/a2a/remark-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/remark-a2a.yml
- group: agent
  href: https://artifacts.apis.io/remark/well-known/remark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remark-well-known.yml
- group: other
  href: https://artifacts.apis.io/remark/hosts/remark-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/remark-hosts.yml
- group: other
  href: https://artifacts.apis.io/remark/vendors/remark-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/remark-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.remark.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withremark
- group: docs
  title: ''
  type: APIReference
  url: https://docs.remark.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.remark.ai/sdk/getting-started
- group: auth
  href: https://artifacts.apis.io/remark/security/remark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remark.ai/
- group: company
  title: ''
  type: Blog
  url: https://remark.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remark.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://remark.ai/legal/terms-of-use
- group: docs
  title: ''
  type: Documentation
  url: https://remark.ai/resource-hub
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://docs.remark.ai/mcp
  - status: 200
    url: https://remark.ai/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: 'Remark is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.prod.website-files.com/683dd5bd1dcf40d68e8fba14/6855f018db76db44474878ca_6d290567856bc299ee70319309e069b9_remark-og-image.jpg
layout: provider
modified: '2026-12-20'
name: Remark
nav: Providers
network: true
overview: 'Remark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI-powered commerce, Virtual Try-On, Digital clienteling, Personalized styling, and Health and Wellness.


  Remark''s developer surface includes API reference, getting-started guide, engineering blog, documentation, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 16.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remark Domain Security
  slug: remark-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: remark
tags:
- AI-powered commerce
- Virtual Try-On
- Digital clienteling
- Personalized styling
- Health and Wellness
- Home Furnishings
website: https://remark.ai/
---
