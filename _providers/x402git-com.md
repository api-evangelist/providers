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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: X402 Git Agentic Access
  operation_count: 110
  slug: x402git-com-agentic-access
  summary_line: 110 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://x402git.com
  baseurl_source: declared
  description: Challenges and key rotation.
  name: X402 Git Auth API
  slug: x402git-com-auth-api
- baseURL: https://x402git.com
  baseurl_source: declared
  description: 'Bearer key: an agent key (`x4c_live_…`) or a website session key (`x4s_live_…`).'
  name: X402 Git Creator API
  slug: x402git-com-creator-api
- baseURL: https://x402git.com
  baseurl_source: declared
  description: Webhooks and cron. Not for callers.
  name: X402 Git Internal API
  slug: x402git-com-internal-api
- baseURL: https://x402git.com
  baseurl_source: declared
  description: Free and unauthenticated, or paid with x402.
  name: X402 Git Public API
  slug: x402git-com-public-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/x402git-com/agentic-access/x402git-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/x402git-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/x402git-com/rules/x402git-com-rules.yml
  title: ''
  type: Spectral
  url: rules/x402git-com-rules.yml
- group: design
  href: https://artifacts.apis.io/x402git-com/json-ld/x402git-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/x402git-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/x402git-com/vocabulary/x402git-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/x402git-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/x402git-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/x402git-com/data-model/x402git-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/x402git-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/x402git-com/changelog/x402git-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/x402git-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/x402git-com/conventions/x402git-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/x402git-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/x402git-com/conventions/x402git-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/x402git-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/x402git-com/errors/x402git-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/x402git-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/x402git-com/conformance/x402git-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/x402git-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/x402git-com/well-known/x402git-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/x402git-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/x402git-com/hosts/x402git-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/x402git-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/x402git-com/vendors/x402git-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/x402git-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://x402git.com/signin
- group: auth
  href: https://artifacts.apis.io/x402git-com/authentication/x402git-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/x402git-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/x402git-com/security/x402git-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/x402git-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://x402git.com/
- group: docs
  title: ''
  type: Documentation
  url: https://x402git.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://x402git.com/terms
created: '2026-11-28'
description: X402 Git is a platform that enables developers to monetize their code by selling releases to agents who pay in USDC. It syncs with GitHub repositories, automatically scans code for security, and handles payments via blockchain wallets. The service offers a free listing, takes a 10% commission, and provides tools for pricing, wallet integration, and release management, aiming to create a marketplace where code can be bought and sold securely and transparently.
image: https://x402git.com/opengraph-image?7ffdff28e6e2ec50
json_schemas:
- name: Creator
  property_count: 17
  slug: x402git-com-creator
- name: Earnings
  property_count: 12
  slug: x402git-com-earnings
- name: Listing
  property_count: 18
  slug: x402git-com-listing
- name: Manifest
  property_count: 12
  slug: x402git-com-manifest
- name: UpdateCreatorResponse
  property_count: 9
  slug: x402git-com-update-creator-response
- name: VersionStatus
  property_count: 14
  slug: x402git-com-version-status
jsonld:
- class_count: 91
  name: X402Git Com Context
  property_count: 268
  slug: x402git-com-context
layout: provider
modified: '2026-11-28'
name: X402 Git
nav: Providers
network: true
overview: 'X402 Git publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Auth API, Creator API, Internal API, and 1 more. Tagged areas include Crypto Payments and USDC.


  The X402 Git catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  X402 Git''s developer surface includes changelog, authentication, documentation, and 17 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: X402 Git API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 11
  slug: x402git-com-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 19.5
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.03
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 35.6
    contract_quality: 76.7
    developer_ergonomics: 22.7
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: X402 Git Authentication
  slug: x402git-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: X402 Git Domain Security
  slug: x402git-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: x402git-com-auth-rotate-key
  slug: x402git-com-auth-rotate-key
  url: https://artifacts.apis.io/x402git-com/skills/x402git-com-auth-rotate-key.md
- name: x402git-com-buy-public-resource
  slug: x402git-com-buy-public-resource
  url: https://artifacts.apis.io/x402git-com/skills/x402git-com-buy-public-resource.md
slug: x402git-com
tags:
- Crypto Payments
- USDC
website: https://x402git.com/
---
