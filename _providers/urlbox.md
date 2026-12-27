---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Urlbox Agentic Access
  operation_count: 5
  slug: urlbox-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.urlbox.com/v1
  baseurl_source: declared
  description: Create screenshot, PDF, and video renders.
  name: Urlbox Render API
  slug: urlbox-render-api
- baseURL: https://api.urlbox.com/v1
  baseurl_source: declared
  description: Stateless, cacheable HMAC-signed GET render URLs.
  name: Urlbox Render Links API
  slug: urlbox-render-links-api
- baseURL: https://api.urlbox.com/v1
  baseurl_source: declared
  description: Poll the status of asynchronous renders.
  name: Urlbox Status API
  slug: urlbox-status-api
- baseURL: https://api.urlbox.com/v1
  baseurl_source: declared
  description: Account render usage for the current billing period.
  name: Urlbox Usage API
  slug: urlbox-usage-api
artifact_total: 18
collections:
- collection_type: open
  name: Urlbox Render API
  slug: open-urlbox-render-api
- collection_type: open
  name: Urlbox Render Render Links API
  slug: open-urlbox-render-links-api
- collection_type: open
  name: Urlbox Render Status API
  slug: open-urlbox-status-api
- collection_type: open
  name: Urlbox Render Usage API
  slug: open-urlbox-usage-api
- collection_type: open
  name: Urlbox API
  slug: open-urlbox
common:
- group: company
  title: ''
  type: Blog
  url: https://urlbox.com/blog
- group: agent
  href: https://artifacts.apis.io/urlbox/agentic-access/urlbox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/urlbox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/urlbox/security/urlbox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/urlbox-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/urlbox/security/urlbox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/urlbox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/urlbox/security/urlbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urlbox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/urlbox/authentication/urlbox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/urlbox-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/urlbox
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/urlbox
- group: company
  title: ''
  type: Website
  url: https://urlbox.com
- group: docs
  title: ''
  type: Documentation
  url: https://urlbox.com/docs
- group: commercial
  href: https://artifacts.apis.io/urlbox/plans/urlbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/urlbox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/urlbox/rate-limits/urlbox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/urlbox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/urlbox/finops/urlbox-finops.yml
  title: ''
  type: FinOps
  url: finops/urlbox-finops.yml
- group: other
  href: https://artifacts.apis.io/urlbox/compliance/urlbox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/urlbox-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/urlbox/urlbox-cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/urlbox/cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/urlbox/claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/urlbox/urlbox-cli
created: '2026-06-20'
description: Urlbox is a website screenshot and rendering API that captures pixel-perfect screenshots, PDFs, and video (MP4/WebM) of any web page or raw HTML. Renders are requested synchronously, asynchronously (with polling or webhooks), or via signed HMAC render links, with hundreds of options for full-page capture, element selectors, PDF layout, ad/cookie-banner blocking, waiting, and S3 storage.
finops:
- has_sources: true
  method: generated
  name: Urlbox Finops
  primary_unit: ''
  service_category: Web and Application Services
  slug: urlbox-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/urlbox.png
layout: provider
modified: '2026-10-06'
name: Urlbox
nav: Providers
network: true
overview: 'Urlbox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Render API, Render Links API, Status API, and 1 more. Tagged areas include Screenshots, Rendering, PDF, Video, and Web Capture.


  The Urlbox catalog on APIs.io includes 1 Spectral governance ruleset.


  Urlbox''s developer surface includes engineering blog, authentication, documentation, and 15 more developer resources.'
plans:
- name: Urlbox Plans Pricing
  plan_count: 5
  slug: urlbox-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 6
  name: Urlbox Rate Limits
  slug: urlbox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Urlbox API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 1
  slug: urlbox-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.77
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 55.5
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/urlbox/urlbox-2026-06-20T200526.png
security:
- kind: authentication
  name: Urlbox Authentication
  slug: urlbox-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Urlbox Domain Security
  slug: urlbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Urlbox Vulnerability Disclosure
  slug: urlbox-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Urlbox Trust Center
  slug: urlbox-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: urlbox
tags:
- Screenshots
- Rendering
- PDF
- Video
- Web Capture
website: https://urlbox.com
---
