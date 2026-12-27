---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
api_count: 8
apis:
- baseURL: https://porter.revinate.com
  baseurl_source: declared
  description: The Hotel Sets API from Revinate — 4 operation(s) for hotel sets.
  name: Revinate Hotel Sets API
  slug: revinate-hotel-sets-api
- baseURL: https://porter.revinate.com
  baseurl_source: declared
  description: The Hotels API from Revinate — 11 operation(s) for hotels.
  name: Revinate Hotels API
  slug: revinate-hotels-api
- baseURL: https://porter.revinate.com
  baseurl_source: declared
  description: The Languages API from Revinate — 2 operation(s) for languages.
  name: Revinate Languages API
  slug: revinate-languages-api
- baseURL: https://porter.revinate.com
  baseurl_source: declared
  description: The Review Sites API from Revinate — 2 operation(s) for review sites.
  name: Revinate Review Sites API
  slug: revinate-review-sites-api
- baseURL: https://porter.revinate.com
  baseurl_source: declared
  description: The Reviews API from Revinate — 2 operation(s) for reviews.
  name: Revinate Reviews API
  slug: revinate-reviews-api
- baseURL: https://porter.revinate.com
  baseurl_source: declared
  description: The Widget Reviews API from Revinate — 1 operation(s) for widget reviews.
  name: Revinate Widget Reviews API
  slug: revinate-widget-reviews-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/revinate/capabilities/revinate-capability-edges.yml
  title: Revinate Business Capability Map
  type: CapabilityMap
  url: capabilities/revinate-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/revinate/overlays/revinate-porter-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/revinate-porter-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/revinate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.revinate.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://porter.revinate.com/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://porter.revinate.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://porter.revinate.com/documentation#api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://porter.revinate.com/documentation#introduction
- group: operate
  title: ''
  type: Support
  url: https://www.revinate.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.revinate.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/revinate
- group: start
  title: ''
  type: Login
  url: https://www.revinate.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.revinate.com/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revinate.com/website-privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.revinate.com/
- group: auth
  href: https://artifacts.apis.io/revinate/security/revinate-trust-center.yml
  title: ''
  type: Compliance
  url: security/revinate-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/revinate/llms/revinate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revinate-llms.txt
- group: agent
  href: https://artifacts.apis.io/revinate/well-known/revinate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revinate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/revinate/scopes/revinate-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/revinate-scopes.yml
- group: auth
  href: https://artifacts.apis.io/revinate/authentication/revinate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revinate-authentication.yml
- group: build
  href: https://artifacts.apis.io/revinate/packages/revinate-packages.yml
  title: ''
  type: Packages
  url: packages/revinate-packages.yml
- group: design
  href: https://artifacts.apis.io/revinate/conformance/revinate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revinate-conformance.yml
- group: design
  href: https://artifacts.apis.io/revinate/lifecycle/revinate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/revinate-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/revinate/security/revinate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revinate-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/revinate/plans/revinate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revinate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/revinate/rate-limits/revinate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/revinate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/revinate/terms/revinate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/revinate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/revinate/privacy/revinate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revinate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/revinate/compliance/revinate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/revinate-compliance.yml
- group: other
  href: https://artifacts.apis.io/revinate/eligibility/revinate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/revinate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/revinate/ai-preferences/revinate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/revinate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/revinate/data-license/revinate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/revinate-data-license.yml
created: '2026-08-26'
description: Revinate is a hospitality technology company providing a Guest Data Platform and CRM for hotels — unifying guest profiles from property-management systems, then driving direct revenue through email marketing, a voice/call-center product, a virtual concierge, and reputation and guest-feedback management. Revinate states it powers 950 million-plus guest profiles and $17.2 billion in direct revenue for over 12,500 hotels worldwide. Its public developer surface is the Porter API — a read-only REST API for structured review data covering 100-plus review sites, exposing hotels, hotel sets, reviews, competitor reviews, review-volume and rating snapshots, survey email statistics, and hospitality-specific sentiment analysis broken out by topic category.
finops:
- has_sources: true
  method: derived
  name: Revinate Finops
  primary_unit: ''
  service_category: ''
  slug: revinate-finops
  template: true
image: https://www.revinate.com/wp-content/uploads/2022/09/revinate-logo-400px.png
layout: provider
modified: '2026-08-26'
name: Revinate
nav: Providers
network: true
overview: 'Revinate publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Hotel Sets API, Hotels API, Languages API, and 3 more. Tagged areas include Hospitality, Hotels, Reviews, Reputation Management, and Guest Data Platform.


  The Revinate catalog on APIs.io includes 1 Spectral governance ruleset.


  Revinate''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 26 more developer resources.'
plans:
- name: Revinate Plans Pricing
  plan_count: 0
  slug: revinate-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Revinate Rate Limits
  slug: revinate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Revinate API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: revinate-rules
scopes:
- name: Revinate Scopes
  scope_count: 14
  slug: revinate-scopes
  summary_line: 14 scopes
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 47.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.72
  coverage:
    artifact_dirs: 37
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 50.7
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/revinate/revinate-2026-09-02T153723.png
security:
- kind: authentication
  name: Revinate Authentication
  slug: revinate-authentication
  summary_line: apiKey/openIdConnect · 4 schemes
- kind: domain-security
  name: Revinate Domain Security
  slug: revinate-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Revinate Vulnerability Disclosure
  slug: revinate-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Revinate Trust Center
  slug: revinate-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: revinate-competitive-benchmark
  slug: revinate-competitive-benchmark
  url: https://artifacts.apis.io/revinate/skills/revinate-competitive-benchmark.md
- name: revinate-display-widget-feed
  slug: revinate-display-widget-feed
  url: https://artifacts.apis.io/revinate/skills/revinate-display-widget-feed.md
- name: revinate-reputation-snapshot
  slug: revinate-reputation-snapshot
  url: https://artifacts.apis.io/revinate/skills/revinate-reputation-snapshot.md
- name: revinate-review-extract
  slug: revinate-review-extract
  url: https://artifacts.apis.io/revinate/skills/revinate-review-extract.md
slug: revinate
tags:
- Hospitality
- Hotels
- Reviews
- Reputation Management
- Guest Data Platform
- CRM
- Sentiment Analysis
- Travel
- Marketing
- Customer Feedback
website: https://www.revinate.com/
---
