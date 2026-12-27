---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Second Closet Agentic Access
  operation_count: 14
  slug: secondcloset-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api-parcel.gobolt.com/v1
  baseurl_source: declared
  description: The Labels API from Second Closet, for labels.
  name: Second Closet Labels API
  slug: secondcloset-labels-api
- baseURL: https://api-parcel.gobolt.com/v1
  baseurl_source: declared
  description: Everything about orders
  name: Second Closet Orders API
  slug: secondcloset-orders-api
- baseURL: https://api-parcel.gobolt.com/v1
  baseurl_source: declared
  description: Everything about shipping rates
  name: Second Closet Rates API
  slug: secondcloset-rates-api
- baseURL: https://api-parcel.gobolt.com/v1
  baseurl_source: declared
  description: Everything about authentication for making API requests
  name: Second Closet Service Accounts & Tokens API
  slug: secondcloset-service-accounts-tokens-api
- baseURL: https://api-parcel.gobolt.com/v1
  baseurl_source: declared
  description: Tracking information about an order
  name: Second Closet Tracking API
  slug: secondcloset-tracking-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/secondcloset/agentic-access/secondcloset-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/secondcloset-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/secondcloset/rules/secondcloset-rules.yml
  title: ''
  type: Spectral
  url: rules/secondcloset-rules.yml
- group: design
  href: https://artifacts.apis.io/secondcloset/vocabulary/secondcloset-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/secondcloset-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/secondcloset/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/secondcloset/data-model/secondcloset-data-model.yml
  title: ''
  type: DataModel
  url: data-model/secondcloset-data-model.yml
- group: operate
  href: https://artifacts.apis.io/secondcloset/changelog/secondcloset-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/secondcloset-changelog.yml
- group: design
  href: https://artifacts.apis.io/secondcloset/conventions/secondcloset-conventions.yml
  title: ''
  type: Conventions
  url: conventions/secondcloset-conventions.yml
- group: start
  href: https://artifacts.apis.io/secondcloset/sandbox/secondcloset-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/secondcloset-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/secondcloset/lifecycle/secondcloset-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/secondcloset-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/secondcloset/lifecycle/secondcloset-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/secondcloset-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/secondcloset/errors/secondcloset-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/secondcloset-problem-types.yml
- group: design
  href: https://artifacts.apis.io/secondcloset/conformance/secondcloset-conformance.yml
  title: ''
  type: Conformance
  url: conformance/secondcloset-conformance.yml
- group: other
  href: https://artifacts.apis.io/secondcloset/overlays/secondcloset-parcel-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/secondcloset-parcel-overlay.yaml
- group: other
  href: https://artifacts.apis.io/secondcloset/hosts/secondcloset-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/secondcloset-hosts.yml
- group: other
  href: https://artifacts.apis.io/secondcloset/vendors/secondcloset-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/secondcloset-vendors.yml
- group: auth
  href: https://artifacts.apis.io/secondcloset/authentication/secondcloset-authentication.yml
  title: ''
  type: Authentication
  url: authentication/secondcloset-authentication.yml
- group: auth
  href: https://artifacts.apis.io/secondcloset/security/secondcloset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secondcloset-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secondcloset.com
created: '2026-12-21'
description: Second Closet is a Toronto-founded company that began in 2017 as a valet self-storage service, picking up, storing and returning customers' items billed by the item or box, and later shifted to third-party logistics, fulfillment and last-mile delivery for Canadian businesses after a 2021 equity raise. Press coverage describes that logistics business continuing under the GoBolt name; secondcloset.com currently returns a Cloudflare edge restriction and no public API or developer documentation has been found.
layout: provider
modified: '2026-12-24'
name: Second Closet
nav: Providers
network: true
overview: 'Second Closet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Labels API, Orders API, Rates API, and 2 more. Tagged areas include Company, Self Storage, Logistics, Fulfillment, and Last Mile Delivery.


  The Second Closet catalog on APIs.io includes 1 Spectral governance ruleset.


  Second Closet''s developer surface includes changelog, sandbox, authentication, and 15 more developer resources.'
plans:
- name: Second Closet Plans Pricing
  plan_count: 0
  slug: secondcloset-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Second Closet Rate Limits
  slug: secondcloset-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Second Closet API Rules
  rule_count: 32
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 2
  slug: secondcloset-rules
scopes:
- name: Second Closet Scopes
  scope_count: 0
  slug: secondcloset-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.53
  coverage:
    artifact_dirs: 26
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 48.7
    developer_ergonomics: 29.7
    discoverability: 62.5
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Second Closet Authentication
  slug: secondcloset-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Second Closet Domain Security
  slug: secondcloset-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: update-order-info
  slug: secondcloset-update-order-info
  url: https://artifacts.apis.io/secondcloset/skills/secondcloset-update-order-info.md
slug: secondcloset
tags:
- Company
- Self Storage
- Logistics
- Fulfillment
- Last Mile Delivery
- Canada
website: https://secondcloset.com
---
