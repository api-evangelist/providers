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
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 30.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://ae.truebiz.io
  baseurl_source: declared
  description: Web Presence Review endpoints allow you to provide information about a business for TrueBiz to review. We look at the content on the website, find social media profiles, review sites, and other broade
  name: TrueBiz Async Web Presence Review API
  slug: truebiz-async-web-presence-review-api
- baseURL: https://ae.truebiz.io
  baseurl_source: declared
  description: The Fraud Searches API from TrueBiz — 2 operation(s) for fraud searches.
  name: TrueBiz Fraud Searches API
  slug: truebiz-fraud-searches-api
- baseURL: https://ae.truebiz.io
  baseurl_source: declared
  description: The History API from TrueBiz — 1 operation(s) for history.
  name: TrueBiz History API
  slug: truebiz-history-api
- baseURL: https://ae.truebiz.io
  baseurl_source: declared
  description: The Industry Discovery API from TrueBiz — 2 operation(s) for industry discovery.
  name: TrueBiz Industry Discovery API
  slug: truebiz-industry-discovery-api
- baseURL: https://ae.truebiz.io
  baseurl_source: declared
  description: The Industry Discovery History API from TrueBiz — 2 operation(s) for industry discovery history.
  name: TrueBiz Industry Discovery History API
  slug: truebiz-industry-discovery-history-api
- baseURL: https://ae.truebiz.io
  baseurl_source: declared
  description: Monitoring alerts endpoints allow you to see what alerts TrueBiz has found during monitoring.
  name: TrueBiz Monitoring Alerts API
  slug: truebiz-monitoring-alerts-api
- baseURL: https://ae.truebiz.io
  baseurl_source: declared
  description: Monitored domain endpoints allow you to see what domains TrueBiz is currently monitoring.
  name: TrueBiz Monitoring Domains API
  slug: truebiz-monitoring-domains-api
- baseURL: https://ae.truebiz.io
  baseurl_source: declared
  description: Web Presence Review endpoints allow you to provide information about a business for TrueBiz to review. We look at the content on the website, find social media profiles, review sites, and other broade
  name: TrueBiz Web Presence Review API
  slug: truebiz-web-presence-review-api
- baseURL: https://ae.truebiz.io
  baseurl_source: declared
  description: Web Presence Review endpoints allow you to provide an input like a domain, url, or email associated with a website for TrueBiz to review. For business or compliance reasons, you may want to directly b
  name: TrueBiz Web Presence Review Blocklist API
  slug: truebiz-web-presence-review-blocklist-api
- baseURL: https://ae.truebiz.io
  baseurl_source: declared
  description: Web Presence Review results are stored with TrueBiz until you request their deletion. These endpoints are designed to allow you to access these historical results.
  name: TrueBiz Web Presence Review History API
  slug: truebiz-web-presence-review-history-api
- baseURL: https://ae.truebiz.io
  baseurl_source: declared
  description: Our website status endpoints help with checking to see if a provided URL is up and that it is not part of a website grouping that TrueBiz does not support.
  name: TrueBiz Website Status API
  slug: truebiz-website-status-api
artifact_total: 24
collections:
- collection_type: open
  name: TrueBiz Web Presence Review Async Web Presence Review Fraud Searches API
  slug: open-truebiz-fraud-searches-api
- collection_type: open
  name: TrueBiz Web Presence Review Async Web Presence Review History API
  slug: open-truebiz-history-api
- collection_type: open
  name: TrueBiz Web Presence Review Async Web Presence Review Industry Discovery API
  slug: open-truebiz-industry-discovery-api
- collection_type: open
  name: TrueBiz Web Presence Review Async Web Presence Review Industry Discovery History API
  slug: open-truebiz-industry-discovery-history-api
- collection_type: open
  name: TrueBiz Web Presence Review Async Web Presence Review Monitoring Alerts API
  slug: open-truebiz-monitoring-alerts-api
- collection_type: open
  name: TrueBiz Web Presence Review Async Web Presence Review Monitoring Domains API
  slug: open-truebiz-monitoring-domains-api
- collection_type: open
  name: TrueBiz Web Presence Review Async Web Presence Review Website Status API
  slug: open-truebiz-website-status-api
common:
- group: other
  href: https://artifacts.apis.io/truebiz/capabilities/truebiz-capability-edges.yml
  title: TrueBiz Business Capability Map
  type: CapabilityMap
  url: capabilities/truebiz-capability-edges.yml
- group: start
  title: ''
  type: Portal
  url: https://ae.truebiz.io/api/v1/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.truebiz.io
- group: docs
  title: ''
  type: APIReference
  url: https://ae.truebiz.io/api/v1/docs
- group: auth
  href: https://artifacts.apis.io/truebiz/authentication/truebiz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truebiz-authentication.yml
- group: design
  href: https://artifacts.apis.io/truebiz/conventions/truebiz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/truebiz-conventions.yml
- group: design
  href: https://artifacts.apis.io/truebiz/errors/truebiz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/truebiz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/truebiz/lifecycle/truebiz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/truebiz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/truebiz/conformance/truebiz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truebiz-conformance.yml
- group: design
  href: https://artifacts.apis.io/truebiz/data-model/truebiz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truebiz-data-model.yml
- group: auth
  href: https://artifacts.apis.io/truebiz/security/truebiz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truebiz-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/truebiz/mcp/truebiz-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/truebiz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/truebiz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/truebiz/overlays/truebiz-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/truebiz-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/truebiz/llms/truebiz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truebiz-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://truebiz.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/truebiz
- group: operate
  title: ''
  type: Support
  url: https://truebiz.io/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.truebiz.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truebiz.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truebiz.io/privacy
- group: company
  title: ''
  type: Website
  url: https://truebiz.io
- group: commercial
  href: https://artifacts.apis.io/truebiz/terms/truebiz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/truebiz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/truebiz/privacy/truebiz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/truebiz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/truebiz/eligibility/truebiz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/truebiz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/truebiz/ai-preferences/truebiz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/truebiz-ai-preferences.yml
created: '2026-07-17'
description: TrueBiz automates merchant risk assessment by analyzing a business's internet footprint. Its Web Presence Review API scores a merchant's legitimacy and risk from a domain plus submitted business details, returning a rich Company profile with fraud-risk analysis, website content flags, customer reviews, connected people and entities, and domain/hosting intelligence. A Monitoring API watches domains continuously and raises alerts, and Blocklist, Industry Discovery, and Fraud Search endpoints round out the platform. Payments providers and financial institutions use TrueBiz to streamline underwriting and ongoing merchant due diligence. The REST API authenticates with an X-API-KEY header and is documented with an OpenAPI 3.0.2 specification.
image: https://truebiz.io/favicon.ico
layout: provider
modified: '2026-07-21'
name: TrueBiz
nav: Providers
network: true
overview: 'TrueBiz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Async Web Presence Review API, Fraud Searches API, History API, and 8 more. Tagged areas include Company, Security, Fraud Prevention, Business Verification, and Merchant Risk.


  The TrueBiz catalog on APIs.io includes 1 Spectral governance ruleset.


  TrueBiz''s developer surface includes developer portal, documentation, API reference, authentication, engineering blog, support, and 20 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: TrueBiz API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: truebiz-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.16
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 54.8
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 38.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/truebiz/truebiz-2026-09-02T164340.png
security:
- kind: authentication
  name: TrueBiz Authentication
  slug: truebiz-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: TrueBiz Domain Security
  slug: truebiz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Manage the TrueBiz domain blocklist
  slug: truebiz-manage-blocklist
  url: https://artifacts.apis.io/truebiz/skills/truebiz-manage-blocklist.md
- name: Monitor a merchant domain with TrueBiz
  slug: truebiz-merchant-monitoring
  url: https://artifacts.apis.io/truebiz/skills/truebiz-merchant-monitoring.md
- name: Run a TrueBiz Web Presence Review
  slug: truebiz-web-presence-review
  url: https://artifacts.apis.io/truebiz/skills/truebiz-web-presence-review.md
slug: truebiz
tags:
- Company
- Security
- Fraud Prevention
- Business Verification
- Merchant Risk
- KYB
- Underwriting
- Payments
- Monitoring
website: https://truebiz.io
---
