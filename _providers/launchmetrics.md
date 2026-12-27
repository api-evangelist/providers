---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Search API for Launchmetrics publications. GET/POST /documents runs a Lucene-syntax query across the indexed publication corpus with filters for period, channel type, topic path, language, country and
  name: Launchmetrics Search API
  slug: launchmetrics-search
- description: Document retrieval API. GET/POST /documents/{ids} returns full publication documents by id with optional response_type and highlight controls; /socialMediaSearch resolves a social media URL to its doc
  name: Launchmetrics Documents API
  slug: launchmetrics-documents
- description: Version 2 of the Launchmetrics document retrieval API, served on its own URI-path version. GET /documents/{ids} and POST /documents retrieve publication documents by identifier. Shares the NAP envelop
  name: Launchmetrics Documents v2 API
  slug: launchmetrics-documents-v2
- description: Media-outlet API. GET/POST /medias/{ids} retrieves online media outlets by id; /medias/search searches online media by query with response_type and limit; /medias/print/search searches the print media
  name: Launchmetrics Medias API
  slug: launchmetrics-medias
- description: Audit log API. GET /auditlogs/{team}{group}{id} returns audit log entries scoped by team, group and object id with type, limit and sort parameters, alongside the standard /ping and /stats health opera
  name: Launchmetrics Auditlogs API
  slug: launchmetrics-auditlogs
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/launchmetrics/security/launchmetrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchmetrics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launchmetrics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nap.launchmetrics.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nap.launchmetrics.com/docs
- group: operate
  title: ''
  type: Support
  url: https://help.launchmetrics.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.launchmetrics.com/
- group: company
  title: ''
  type: Blog
  url: https://www.launchmetrics.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/launchmetrics
- group: commercial
  title: ''
  type: Pricing
  url: https://www.launchmetrics.com/launchmetrics-pricing-solutions
- group: start
  title: ''
  type: Login
  url: https://connect.launchmetrics.com/Account/Login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://connect.launchmetrics.com/Home/en/GeneralTerms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.launchmetrics.com/en/product-portal-privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.launchmetrics.com/
- group: auth
  href: https://artifacts.apis.io/launchmetrics/authentication/launchmetrics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/launchmetrics-authentication.yml
- group: design
  href: https://artifacts.apis.io/launchmetrics/conventions/launchmetrics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/launchmetrics-conventions.yml
- group: design
  href: https://artifacts.apis.io/launchmetrics/errors/launchmetrics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/launchmetrics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/launchmetrics/lifecycle/launchmetrics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/launchmetrics-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/launchmetrics/sandbox/launchmetrics-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/launchmetrics-sandbox.yml
- group: design
  href: https://artifacts.apis.io/launchmetrics/conformance/launchmetrics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/launchmetrics-conformance.yml
- group: design
  href: https://artifacts.apis.io/launchmetrics/data-model/launchmetrics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/launchmetrics-data-model.yml
- group: build
  href: https://artifacts.apis.io/launchmetrics/packages/launchmetrics-packages.yml
  title: ''
  type: Packages
  url: packages/launchmetrics-packages.yml
- group: agent
  href: https://artifacts.apis.io/launchmetrics/llms/launchmetrics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launchmetrics-llms.txt
- group: agent
  href: https://artifacts.apis.io/launchmetrics/well-known/launchmetrics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/launchmetrics-well-known.yml
- group: other
  href: https://artifacts.apis.io/launchmetrics/well-known/launchmetrics-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/launchmetrics-api-catalog.json
- group: commercial
  href: https://artifacts.apis.io/launchmetrics/plans/launchmetrics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchmetrics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/launchmetrics/rate-limits/launchmetrics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/launchmetrics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/launchmetrics/terms/launchmetrics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/launchmetrics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/launchmetrics/privacy/launchmetrics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/launchmetrics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/launchmetrics/eligibility/launchmetrics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/launchmetrics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/launchmetrics/ai-preferences/launchmetrics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/launchmetrics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/launchmetrics/data-license/launchmetrics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/launchmetrics-data-license.yml
created: '2026-08-17'
description: Launchmetrics is the Brand Performance Cloud for the fashion, luxury and beauty (FLB) industries, formed from Fashion GPS and Augure and headquartered in Paris and New York. Its SaaS platform bundles Discover (PR and social media monitoring), Insights (brand performance benchmarking and Media Impact Value), Samples (product sample tracking and logistics), Events (event, RSVP and seating management), Contacts (contact and mailing management) and Spotlight (visual asset galleries). Launchmetrics publishes a small, public REST API reference at nap.launchmetrics.com/docs covering five services — Search, Documents, Documents v2, Medias and Auditlogs — that expose the publication, media-outlet and audit-log data behind Discover and Insights. Requests are authenticated with an app_id issued by Launchmetrics R&D, optionally strengthened with an HMAC-SHA1 request signature. A separate Events API is marketed as a CRM connector but is sales-gated with no public reference.
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-08-17'
name: Launchmetrics
nav: Providers
network: true
overview: 'Launchmetrics is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Marketing, Public Relations, and Media Monitoring.


  Launchmetrics'' developer surface includes documentation, API reference, support, engineering blog, pricing, authentication, sandbox, and 24 more developer resources.'
plans:
- name: Launchmetrics Plans Pricing
  plan_count: 0
  slug: launchmetrics-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Launchmetrics Rate Limits
  slug: launchmetrics-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 22.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.79
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 89.3
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 22.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/launchmetrics/launchmetrics-2026-09-02T150220.png
security:
- kind: authentication
  name: Launchmetrics Authentication
  slug: launchmetrics-authentication
  summary_line: apiKey/custom-signature · 2 schemes
- kind: domain-security
  name: Launchmetrics Domain Security
  slug: launchmetrics-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Launchmetrics Vulnerability Disclosure
  slug: launchmetrics-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: launchmetrics
tags:
- Company
- Software-as-a-Service
- Marketing
- Public Relations
- Media Monitoring
- Social Media
- Analytics
- Fashion
- Luxury
- Beauty
- Brand Performance
- Event Management
- Search
website: https://launchmetrics.com/
---
