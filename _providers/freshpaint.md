---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Freshpaint Agentic Access
  operation_count: 1
  slug: freshpaint-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Destinations are the marketing, analytics, advertising, and data-warehouse tools Freshpaint forwards collected events to. Destinations are configured in the Freshpaint app; per-event routing is contro
  name: Freshpaint Destinations
  slug: freshpaint-destinations
- baseURL: https://api.perfalytics.com
  baseurl_source: declared
  description: The Events API from Freshpaint — 1 operation(s) for events.
  name: Freshpaint Events API
  phrasing_intents:
  - id: track
    intent: Send a server-side event from my backend
    question: Can I send page views and screen views from my server as well as my frontend?
  phrasing_ops: 1
  slug: freshpaint-events-api
artifact_total: 14
collections:
- collection_type: open
  name: Freshpaint HTTP Events API
  slug: open-freshpaint-events-api
- collection_type: open
  name: Freshpaint HTTP API
  slug: open-freshpaint
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.freshpaint.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/freshpaint/capabilities/freshpaint-capability-edges.yml
  title: Freshpaint Business Capability Map
  type: CapabilityMap
  url: capabilities/freshpaint-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freshpaint/agentic-access/freshpaint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freshpaint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freshpaint/security/freshpaint-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/freshpaint-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/freshpaint/security/freshpaint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshpaint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freshpaint/authentication/freshpaint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freshpaint-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freshpaint-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freshpaint
- group: company
  title: ''
  type: Website
  url: https://www.freshpaint.io
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.freshpaint.io
- group: commercial
  href: https://artifacts.apis.io/freshpaint/plans/freshpaint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freshpaint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/freshpaint/rate-limits/freshpaint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freshpaint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freshpaint/finops/freshpaint-finops.yml
  title: ''
  type: FinOps
  url: finops/freshpaint-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.freshpaint.io/blog
- group: build
  href: https://artifacts.apis.io/freshpaint/packages/freshpaint-packages.yml
  title: ''
  type: Packages
  url: packages/freshpaint-packages.yml
- group: build
  href: https://artifacts.apis.io/freshpaint/packages/freshpaint-packages.yml
  title: ''
  type: SDKs
  url: packages/freshpaint-packages.yml
- group: agent
  href: https://artifacts.apis.io/freshpaint/llms/freshpaint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freshpaint-llms.txt
- group: design
  href: https://artifacts.apis.io/freshpaint/lifecycle/freshpaint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/freshpaint-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.freshpaint.io
- group: operate
  href: https://artifacts.apis.io/freshpaint/changelog/freshpaint-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/freshpaint-changelog.yml
- group: design
  href: https://artifacts.apis.io/freshpaint/conventions/freshpaint-conventions.yml
  title: ''
  type: Conventions
  url: conventions/freshpaint-conventions.yml
- group: design
  href: https://artifacts.apis.io/freshpaint/conventions/freshpaint-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/freshpaint-conventions.yml
- group: design
  href: https://artifacts.apis.io/freshpaint/conformance/freshpaint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freshpaint-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.freshpaint.io/
- group: agent
  href: https://artifacts.apis.io/freshpaint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.freshpaint.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.freshpaint.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freshpaint.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freshpaint.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.freshpaint.io/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.freshpaint.io/faq
- group: commercial
  href: https://artifacts.apis.io/freshpaint/terms/freshpaint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freshpaint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freshpaint/privacy/freshpaint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freshpaint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/freshpaint/eligibility/freshpaint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/freshpaint-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/freshpaint/data-license/freshpaint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/freshpaint-data-license.yml
created: '2026-06-25'
description: Freshpaint is a healthcare privacy platform and customer-data platform that collects first-party event data and governs it for HIPAA compliance before fanning it out to 100+ marketing, analytics, and data destinations. Its server-side HTTP API ingests track, identify, page, and screen events at https://api.perfalytics.com/track authenticated with an environment token.
finops:
- has_sources: true
  method: derived
  name: Freshpaint Finops
  primary_unit: ''
  service_category: ''
  slug: freshpaint-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freshpaint.png
layout: provider
modified: '2026-10-06'
name: Freshpaint
nav: Providers
network: true
overview: 'Freshpaint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Events API, and 1 more. Tagged areas include Customer Data Platform, Event Tracking, Healthcare, HIPAA, and Privacy.


  The Freshpaint catalog on APIs.io includes 1 Spectral governance ruleset.


  Freshpaint''s developer surface includes authentication, documentation, engineering blog, changelog, pricing, signup flow, support, and 28 more developer resources.'
plans:
- name: Freshpaint Plans Pricing
  plan_count: 3
  slug: freshpaint-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Freshpaint Rate Limits
  slug: freshpaint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Freshpaint API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: freshpaint-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.68
  coverage:
    artifact_dirs: 38
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 55.3
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freshpaint/freshpaint-2026-07-25T215208.png
security:
- kind: authentication
  name: Freshpaint Authentication
  slug: freshpaint-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Freshpaint Domain Security
  slug: freshpaint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Freshpaint Trust Center
  slug: freshpaint-trust-center
  summary_line: SOC 2 Type 2, HIPAA
skill_count: 2
skills:
- name: Identify a user and emit page/screen events server-side
  slug: freshpaint-identify-and-page-events
  url: https://artifacts.apis.io/freshpaint/skills/freshpaint-identify-and-page-events.md
- name: Send a server-side event to Freshpaint
  slug: freshpaint-send-server-side-event
  url: https://artifacts.apis.io/freshpaint/skills/freshpaint-send-server-side-event.md
slug: freshpaint
tags:
- Customer Data Platform
- Event Tracking
- Healthcare
- HIPAA
- Privacy
- Analytics
website: https://www.freshpaint.io
---
