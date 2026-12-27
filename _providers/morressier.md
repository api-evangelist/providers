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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Morressier Agentic Access
  operation_count: 15
  slug: morressier-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.morressier.com
  baseurl_source: declared
  description: The DiscussionService API from Morressier, for discussionservice.
  name: Morressier Discussion Service API
  slug: morressier-discussionservice-api
- baseURL: https://api.morressier.com
  baseurl_source: declared
  description: The OrganizationService API from Morressier, for organizationservice.
  name: Morressier Organization Service API
  slug: morressier-organizationservice-api
- baseURL: https://api.morressier.com
  baseurl_source: declared
  description: The PosterService API from Morressier, for posterservice.
  name: Morressier Poster Service API
  slug: morressier-posterservice-api
- baseURL: https://api.morressier.com
  baseurl_source: declared
  description: The SpieService API from Morressier, for spieservice.
  name: Morressier Spie Service API
  slug: morressier-spieservice-api
- baseURL: https://api.morressier.com
  baseurl_source: declared
  description: The UserService API from Morressier, for userservice.
  name: Morressier User Service API
  slug: morressier-userservice-api
- baseURL: https://api.morressier.com
  baseurl_source: declared
  description: The Event Service API from Morressier, for event service.
  name: Morressier Event Service API
  slug: morressier-event-service-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/morressier/agentic-access/morressier-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/morressier-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/morressier/rules/morressier-rules.yml
  title: ''
  type: Spectral
  url: rules/morressier-rules.yml
- group: design
  href: https://artifacts.apis.io/morressier/vocabulary/morressier-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/morressier-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/morressier/data-model/morressier-data-model.yml
  title: ''
  type: DataModel
  url: data-model/morressier-data-model.yml
- group: design
  href: https://artifacts.apis.io/morressier/errors/morressier-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/morressier-problem-types.yml
- group: design
  href: https://artifacts.apis.io/morressier/conformance/morressier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/morressier-conformance.yml
- group: other
  href: https://artifacts.apis.io/morressier/hosts/morressier-hosts.yml
  title: ''
  type: Hosts
  url: hosts/morressier-hosts.yml
- group: other
  href: https://artifacts.apis.io/morressier/vendors/morressier-vendors.yml
  title: ''
  type: Vendors
  url: vendors/morressier-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.morressier.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.morressier.com/knowledge?hsLang=en
- group: start
  title: ''
  type: SignUp
  url: https://www.morressier.com/create-account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.morressier.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.morressier.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.morressier.com/products/releases
- group: docs
  title: ''
  type: APIReference
  url: https://docs.morressier.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Morressier
- group: auth
  href: https://artifacts.apis.io/morressier/security/morressier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morressier-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.morressier.com
created: '2026-12-16'
description: Morressier provides a platform that restores trust in scientific research through fraud detection, identity verification, and automated workflows covering all points of the research lifecycle. Their solutions help publishers, researchers, and institutions ensure data integrity, streamline submissions, and enhance collaboration across the scientific community.
layout: provider
modified: '2026-12-16'
name: Morressier
nav: Providers
network: true
overview: 'Morressier publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Discussion Service API, Organization Service API, Poster Service API, and 3 more. Tagged areas include Company, Science, Research, and Platform.


  The Morressier catalog on APIs.io includes 1 Spectral governance ruleset.


  Morressier''s developer surface includes support, signup flow, changelog, API reference, and 14 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Morressier API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: morressier-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.72
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 35.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Morressier Domain Security
  slug: morressier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: morressier
tags:
- Company
- Science
- Research
- Platform
website: https://www.morressier.com
---
