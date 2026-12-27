---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{secure-domain}
  baseurl_source: declared
  description: Key-authenticated REST API for the RebelMouse publishing platform, served on each customer site's secure domain. It manages posts, drafts, scheduled posts, sections, tags, authors, images, DAM assets,
  name: RebelMouse API
  slug: rebelmouse-api
artifact_total: 17
common:
- group: build
  href: https://artifacts.apis.io/rebelmouse/integrations/rebelmouse-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rebelmouse-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/rebelmouse/rules/rebelmouse-rules.yml
  title: ''
  type: Spectral
  url: rules/rebelmouse-rules.yml
- group: design
  href: https://artifacts.apis.io/rebelmouse/json-ld/rebelmouse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rebelmouse-context.jsonld
- group: design
  href: https://artifacts.apis.io/rebelmouse/vocabulary/rebelmouse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rebelmouse-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rebelmouse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rebelmouse/data-model/rebelmouse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rebelmouse-data-model.yml
- group: design
  href: https://artifacts.apis.io/rebelmouse/conventions/rebelmouse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rebelmouse-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rebelmouse/security/rebelmouse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rebelmouse-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.rebelmouse.com/bug-bounty-program
- group: auth
  href: https://artifacts.apis.io/rebelmouse/security/rebelmouse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rebelmouse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rebelmouse/authentication/rebelmouse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rebelmouse-authentication.yml
- group: design
  href: https://artifacts.apis.io/rebelmouse/lifecycle/rebelmouse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rebelmouse-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rebelmouse/errors/rebelmouse-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/rebelmouse-error-codes.yml
- group: design
  href: https://artifacts.apis.io/rebelmouse/conformance/rebelmouse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rebelmouse-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rebelmouse/llms/rebelmouse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rebelmouse-llms.txt
- group: agent
  href: https://artifacts.apis.io/rebelmouse/well-known/rebelmouse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rebelmouse-well-known.yml
- group: other
  href: https://artifacts.apis.io/rebelmouse/hosts/rebelmouse-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rebelmouse-hosts.yml
- group: other
  href: https://artifacts.apis.io/rebelmouse/vendors/rebelmouse-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rebelmouse-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.rebelmouse.com/
- group: auth
  href: https://artifacts.apis.io/rebelmouse/security/rebelmouse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebelmouse-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.rebelmouse.com/documentation/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.rebelmouse.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://apis.rebelmouse.dev/api/reference/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://apis.rebelmouse.dev/api/getting-started.html
- group: company
  title: ''
  type: Blog
  url: https://www.rebelmouse.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.rebelmouse.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rebelmouse.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rebelmouse.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rebelmouse.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.rebelmouse.com/contact-sales-cms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rebelmouse.com/privacy-policy
created: '2026-12-23'
description: RebelMouse is a publishing platform and content management system (CMS) for media companies and brands, providing hosted websites, an editorial dashboard, layout and design tools, newsletters, paywalls, comments and AI-assisted publishing. Its developer surface is a key-authenticated REST API served on each customer's secure domain under /api/1.3 (posts, drafts, sections, tags, authors, images, DAM assets, documents, badges) plus Core endpoints for pages, routing, search, streams, paywall subscriptions, users and talks, documented at apis.rebelmouse.dev.
image: https://assets.rbl.ms/68935859/origin.png
json_schemas:
- name: GetApi13DamAssetsIdResponse
  property_count: 24
  slug: rebelmouse-get-api13-dam-assets-id-response
- name: GetApi13ScraperResponse
  property_count: 13
  slug: rebelmouse-get-api13-scraper-response
- name: GetCoreStatsV4PostsPostidReportsGeneralResponse
  property_count: 61
  slug: rebelmouse-get-core-stats-v4-posts-postid-reports-general-response
- name: PostApi13DamAssetsResponse
  property_count: 22
  slug: rebelmouse-post-api13-dam-assets-response
- name: PostApi13SectionsRequest
  property_count: 11
  slug: rebelmouse-post-api13-sections-request
- name: PutApi13DamAssetsIdResponse
  property_count: 22
  slug: rebelmouse-put-api13-dam-assets-id-response
jsonld:
- class_count: 120
  name: Rebelmouse Context
  property_count: 209
  slug: rebelmouse-context
layout: provider
modified: '2026-12-23'
name: RebelMouse
nav: Providers
network: true
overview: 'RebelMouse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CMS, Publishing, Media, and Content Management.


  The RebelMouse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RebelMouse''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 24 more developer resources.'
plans:
- name: RebelMouse Plans Pricing
  plan_count: 0
  slug: rebelmouse-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: RebelMouse Rate Limits
  slug: rebelmouse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: RebelMouse API Rules
  rule_count: 49
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 4
  slug: rebelmouse-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    base: 38.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.39
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 23.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RebelMouse Authentication
  slug: rebelmouse-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: RebelMouse Domain Security
  slug: rebelmouse-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RebelMouse Vulnerability Disclosure
  slug: rebelmouse-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: RebelMouse Trust Center
  slug: rebelmouse-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: rebelmouse-create-and-fetch-author
  slug: rebelmouse-create-and-fetch-author
  url: https://artifacts.apis.io/rebelmouse/skills/rebelmouse-create-and-fetch-author.md
- name: rebelmouse-create-update-delete-page
  slug: rebelmouse-create-update-delete-page
  url: https://artifacts.apis.io/rebelmouse/skills/rebelmouse-create-update-delete-page.md
slug: rebelmouse
tags:
- Company
- CMS
- Publishing
- Media
- Content Management
- Digital Publishing
- Websites
website: https://www.rebelmouse.com/
---
