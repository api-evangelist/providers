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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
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
  score: 34.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.issuu.com/v2
  baseurl_source: declared
  description: The drafts API from Issuu, for drafts.
  name: Issuu Drafts API
  slug: issuu-drafts-api
- baseURL: https://api.issuu.com/v2
  baseurl_source: declared
  description: The oauth API from Issuu, for oauth.
  name: Issuu OAuth API
  slug: issuu-oauth-api
- baseURL: https://api.issuu.com/v2
  baseurl_source: declared
  description: The publications API from Issuu, for publications.
  name: Issuu Publications API
  slug: issuu-publications-api
- baseURL: https://api.issuu.com/v2
  baseurl_source: declared
  description: The stacks API from Issuu, for stacks.
  name: Issuu Stacks API
  slug: issuu-stacks-api
- baseURL: https://api.issuu.com/v2
  baseurl_source: declared
  description: The statistics API from Issuu, for statistics.
  name: Issuu Statistics API
  slug: issuu-statistics-api
- baseURL: https://api.issuu.com/v2
  baseurl_source: declared
  description: The user API from Issuu, for user.
  name: Issuu User API
  slug: issuu-user-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/issuu/capabilities/issuu-capability-edges.yml
  title: Issuu Business Capability Map
  type: CapabilityMap
  url: capabilities/issuu-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/issuu/rules/issuu-rules.yml
  title: ''
  type: Spectral
  url: rules/issuu-rules.yml
- group: design
  href: https://artifacts.apis.io/issuu/json-ld/issuu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/issuu-context.jsonld
- group: design
  href: https://artifacts.apis.io/issuu/vocabulary/issuu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/issuu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/issuu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/issuu/data-model/issuu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/issuu-data-model.yml
- group: design
  href: https://artifacts.apis.io/issuu/errors/issuu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/issuu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/issuu/conformance/issuu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/issuu-conformance.yml
- group: auth
  href: https://artifacts.apis.io/issuu/well-known/issuu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/issuu-security.txt
- group: agent
  href: https://artifacts.apis.io/issuu/well-known/issuu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/issuu-well-known.yml
- group: other
  href: https://artifacts.apis.io/issuu/hosts/issuu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/issuu-hosts.yml
- group: other
  href: https://artifacts.apis.io/issuu/vendors/issuu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/issuu-vendors.yml
- group: build
  href: https://artifacts.apis.io/issuu/packages/issuu-packages.yml
  title: ''
  type: SDKs
  url: packages/issuu-packages.yml
- group: build
  href: https://artifacts.apis.io/issuu/packages/issuu-packages.yml
  title: ''
  type: Packages
  url: packages/issuu-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://issuu.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://help.issuu.com/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://issuu.com/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://issuu.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://issuu.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://issuu.com/press
- group: start
  title: ''
  type: Login
  url: https://issuu.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://developer.issuu.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.issuu.com/v2/reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/issuu
- group: auth
  href: https://artifacts.apis.io/issuu/scopes/issuu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/issuu-scopes.yml
- group: auth
  href: https://artifacts.apis.io/issuu/authentication/issuu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/issuu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/issuu/security/issuu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/issuu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/issuu/security/issuu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/issuu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://issuu.com
created: '2026-12-04'
description: Issuu is a digital publishing platform that enables creators, publishers, and brands to transform content into interactive, page‑turning flipbooks and magazines. Users can upload PDFs, design publications with built‑in tools, embed them on websites, share via links, and access analytics on readership and engagement. The service supports teams, social media integration, and monetization options, catering to industries such as education, marketing, publishing, and retail.
jsonld:
- class_count: 41
  name: Issuu Context
  property_count: 86
  slug: issuu-context
layout: provider
modified: '2026-12-04'
name: Issuu
nav: Providers
network: true
overview: 'Issuu publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Drafts API, OAuth API, Publications API, and 3 more. Tagged areas include Publishing, Digital Media, Content Creation, Marketing, and Education.


  The Issuu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Issuu''s developer surface includes support, pricing, documentation, API reference, authentication, and 24 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Issuu API Rules
  rule_count: 53
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 9
  slug: issuu-rules
scopes:
- name: Issuu Scopes
  scope_count: 4
  slug: issuu-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 18.4
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.65
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/issuu/issuu-2026-12-08T221408.png
security:
- kind: authentication
  name: Issuu Authentication
  slug: issuu-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Issuu Domain Security
  slug: issuu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Issuu Vulnerability Disclosure
  slug: issuu-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: issuu-create-stack-with-items
  slug: issuu-create-stack-with-items
  url: https://artifacts.apis.io/issuu/skills/issuu-create-stack-with-items.md
- name: issuu-draft-publish-workflow
  slug: issuu-draft-publish-workflow
  url: https://artifacts.apis.io/issuu/skills/issuu-draft-publish-workflow.md
- name: issuu-get-publication-details
  slug: issuu-get-publication-details
  url: https://artifacts.apis.io/issuu/skills/issuu-get-publication-details.md
slug: issuu
tags:
- Publishing
- Digital Media
- Content Creation
- Marketing
- Education
- Company
website: https://issuu.com
---
