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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Zencity provides APIs for its community engagement platform, but no machine‑readable contract was found.
  name: Zencity API
  slug: zencity-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/zencity-businessproductivity-software/llms/zencity-businessproductivity-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zencity-businessproductivity-software-llms.txt
- group: agent
  href: https://artifacts.apis.io/zencity-businessproductivity-software/well-known/zencity-businessproductivity-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zencity-businessproductivity-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/zencity-businessproductivity-software/hosts/zencity-businessproductivity-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zencity-businessproductivity-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/zencity-businessproductivity-software/vendors/zencity-businessproductivity-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zencity-businessproductivity-software-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zencity.io/uk/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zencity.io/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://zencity.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://zencity.io/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://zencity.io/team
- group: company
  title: ''
  type: Blog
  url: https://zencity.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zencity
- group: auth
  href: https://artifacts.apis.io/zencity-businessproductivity-software/security/zencity-businessproductivity-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zencity-businessproductivity-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zencity.io
- group: docs
  title: ''
  type: Documentation
  url: https://help.zencity.io/
coverage:
  checked: '2026-12-18'
  detail: The provider's documentation pages are public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be discovered despite probing known paths.
  evidence:
  - status: 404
    url: https://api.zencity.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Zencity provides AI-native community engagement platforms for local governments, enabling them to gather citizen feedback, monitor sentiment, run surveys, and embed community insights into decision‑making processes. Over 600 municipalities worldwide use Zencity to improve transparency, responsiveness, and public trust through data‑driven governance.
image: https://cdn.prod.website-files.com/6ac0b4c488f437100e88f197/6aec2c033bd6c01d2b71f3bb_og_image.jpg
layout: provider
modified: '2026-12-18'
name: Zencity
nav: Providers
network: true
overview: 'Zencity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Community Engagement, Government, and Software-as-a-Service.


  Zencity''s developer surface includes pricing, engineering blog, documentation, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 13.3
      score: 15.2
      weight: 0.15
    base: 14.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zencity Domain Security
  slug: zencity-businessproductivity-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zencity-businessproductivity-software
tags:
- Company
- Artificial Intelligence
- Community Engagement
- Government
- Software-as-a-Service
- Local Government
- AI Analytics
- Survey Platform
- Public Safety
- Citizen Feedback
- Workflow Management
website: https://zencity.io
---
