---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 3
  name: Badgr Agentic Access
  operation_count: 48
  slug: badgr-agentic-access
  summary_line: 48 operations · 26 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.badgr.io/v2
  baseurl_source: declared
  description: The Assertions API from Badgr — 6 operation(s) for assertions.
  name: Badgr Assertions API
  slug: badgr-assertions-api
- baseURL: https://api.badgr.io/v2
  baseurl_source: declared
  description: The Authentication API from Badgr — 5 operation(s) for authentication.
  name: Badgr Authentication API
  slug: badgr-authentication-api
- baseURL: https://api.badgr.io/v2
  baseurl_source: declared
  description: The Backpack API from Badgr — 5 operation(s) for backpack.
  name: Badgr Backpack API
  slug: badgr-backpack-api
- baseURL: https://api.badgr.io/v2
  baseurl_source: declared
  description: The BadgeClasses API from Badgr — 4 operation(s) for badgeclasses.
  name: Badgr BadgeClasses API
  slug: badgr-badgeclasses-api
- baseURL: https://api.badgr.io/v2
  baseurl_source: declared
  description: The Collections API from Badgr — 3 operation(s) for collections.
  name: Badgr Collections API
  slug: badgr-collections-api
- baseURL: https://api.badgr.io/v2
  baseurl_source: declared
  description: The Issuers API from Badgr — 3 operation(s) for issuers.
  name: Badgr Issuers API
  slug: badgr-issuers-api
- baseURL: https://api.badgr.io/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Users API from Badgr — 3 operation(s) for users.
  name: Badgr Users API
  slug: badgr-users-api
artifact_total: 23
collections:
- collection_type: open
  name: Badgr Assertions API
  slug: open-badgr-assertions-api
- collection_type: open
  name: Badgr Assertions Authentication API
  slug: open-badgr-authentication-api
- collection_type: open
  name: Badgr Assertions Backpack API
  slug: open-badgr-backpack-api
- collection_type: open
  name: Badgr Assertions BadgeClasses API
  slug: open-badgr-badgeclasses-api
- collection_type: open
  name: Badgr Assertions Collections API
  slug: open-badgr-collections-api
- collection_type: open
  name: Badgr Assertions Issuers API
  slug: open-badgr-issuers-api
- collection_type: open
  name: Badgr Assertions Users API
  slug: open-badgr-users-api
- collection_type: open
  name: Badgr API
  slug: open-badgr
common:
- group: company
  title: ''
  type: Blog
  url: https://badgr.com/blog/
- group: other
  href: https://artifacts.apis.io/badgr/capabilities/badgr-capability-edges.yml
  title: Badgr Business Capability Map
  type: CapabilityMap
  url: capabilities/badgr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/badgr/agentic-access/badgr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/badgr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/badgr/security/badgr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/badgr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/badgr/authentication/badgr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/badgr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/badgr/scopes/badgr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/badgr-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/concentricsky
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/instructure
- group: company
  title: ''
  type: Website
  url: https://badgr.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.badgr.io/docs/v2/
- group: commercial
  href: https://artifacts.apis.io/badgr/plans/badgr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/badgr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/badgr/rate-limits/badgr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/badgr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/badgr/finops/badgr-finops.yml
  title: ''
  type: FinOps
  url: finops/badgr-finops.yml
created: '2026-07-05'
description: Badgr is an open digital badging and micro-credentialing platform built on the Open Badges standard. Originally created by Concentric Sky, Badgr is now operated by Instructure as Canvas Credentials (and folded into Parchment Digital Badges). It lets organizations issue verifiable, portable achievement badges and learners collect them in a shareable Backpack. The platform is backed by the open-source badgr-server (github.com/concentricsky/badgr-server), which implements Open Badges 2.0/2.1 (Badge Connect). The documented REST API (base https://api.badgr.io/v2, with regional deployments in the EU, Canada, and Australia) uses OAuth2 bearer tokens and exposes Issuers, BadgeClasses, Assertions (awarded badges), the learner Backpack, Collections, and Users.
finops:
- has_sources: true
  method: generated
  name: Badgr Finops
  primary_unit: ''
  service_category: Education and Credentialing
  slug: badgr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/badgr.png
layout: provider
modified: '2026-10-06'
name: Badgr
nav: Providers
network: true
overview: 'Badgr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Assertions API, Authentication API, Backpack API, and 4 more. Tagged areas include Digital Badges, Open Badges, Micro-Credentials, Credentialing, and Verifiable Credentials.


  The Badgr catalog on APIs.io includes 1 Spectral governance ruleset.


  Badgr''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Badgr Plans Pricing
  plan_count: 4
  slug: badgr-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Badgr Rate Limits
  slug: badgr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Badgr API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: badgr-rules
scopes:
- name: Badgr Scopes
  scope_count: 3
  slug: badgr-scopes
  summary_line: 3 scopes · password/authorizationCode
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 18.4
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.84
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.2
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/badgr/badgr-2026-07-25T202239.png
security:
- kind: authentication
  name: Badgr Authentication
  slug: badgr-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Badgr Domain Security
  slug: badgr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: badgr
tags:
- Digital Badges
- Open Badges
- Micro-Credentials
- Credentialing
- Verifiable Credentials
- Education
- Open Source
website: https://badgr.com
---
