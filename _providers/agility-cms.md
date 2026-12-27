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
    agent_skills: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST and GraphQL APIs for fetching, syncing, and managing content from Agility CMS, with CDN delivery across global and regional endpoints.
  name: Agility CMS API
  slug: api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/agility-cms/security/agility-cms-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agility-cms-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/agility-cms/security/agility-cms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agility-cms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agility-cms/security/agility-cms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agility-cms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agilitycms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agilitycms.com/docs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agilitycms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agility
- group: commercial
  title: ''
  type: Pricing
  url: https://agilitycms.com/product/pricing
- group: commercial
  href: https://artifacts.apis.io/agility-cms/plans/agility-cms-plans.md
  title: ''
  type: Plans
  url: plans/agility-cms-plans.md
- group: operate
  href: https://artifacts.apis.io/agility-cms/rate-limits/agility-cms-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/agility-cms-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/agility-cms/finops/agility-cms-finops.md
  title: ''
  type: FinOps
  url: finops/agility-cms-finops.md
- group: company
  title: ''
  type: Blog
  url: https://agilitycms.com/blog
- group: other
  href: https://artifacts.apis.io/agility-cms/compliance/agility-cms-compliance.yml
  title: ''
  type: Attestations
  url: compliance/agility-cms-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agility/mcp-server
created: 2026-06-14
description: Headless CMS with a GraphQL content API, page management, multi-site support, and integration SDKs for Next.js, Gatsby, Nuxt, and other frameworks.
graphqls:
- description: 'Source: https://agilitycms.com/docs/developers/graphql-api'
  name: Agility CMS GraphQL API
  slug: agility-cms-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agility-cms.png
layout: provider
modified: '2026-06-14'
name: Agility CMS
nav: Providers
network: true
overview: 'Agility CMS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Headless CMS, Content Management, REST, and Multi-Site.


  Agility CMS''s developer surface includes documentation, pricing, engineering blog, and 11 more developer resources.'
random_paper: 3
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 26.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 45.1
    developer_ergonomics: 17.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 27.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agility-cms/agility-cms-2026-06-20T170242.png
security:
- kind: domain-security
  name: Agility CMS Domain Security
  slug: agility-cms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agility CMS Vulnerability Disclosure
  slug: agility-cms-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Agility CMS Trust Center
  slug: agility-cms-trust-center
  summary_line: SOC 2, GDPR
slug: agility-cms
tags:
- GraphQL
- Headless CMS
- Content Management
- REST
- Multi-Site
website: https://agilitycms.com/
---
