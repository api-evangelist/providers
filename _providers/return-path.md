---
access_model:
  confidence: medium
  label: Enterprise, contact sales
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - https://www.validity.com/pricing/
  - https://developer.everest.validity.com/
  - '{''url'': ''https://www.returnpath.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.validity.com/capabilities/engage-inbox-placement-and-deliverability/ — a different registrable domain (returnpath.com -> validity.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 11
apis:
- baseURL: https://api.everest.validity.com/api
  baseurl_source: declared
  description: The Account Services API from Return Path — 13 operation(s) for account services.
  name: Return Path Account Services API
  slug: return-path-account-services-api
- baseURL: https://api.everest.validity.com/api
  baseurl_source: declared
  description: The Apps & Integrations API from Return Path — 12 operation(s) for apps & integrations.
  name: Return Path Apps & Integrations API
  slug: return-path-apps-integrations-api
- baseURL: https://api.everest.validity.com/api
  baseurl_source: declared
  description: The Certification API from Return Path — 2 operation(s) for certification.
  name: Return Path Certification API
  slug: return-path-certification-api
- baseURL: https://api.everest.validity.com/api
  baseurl_source: declared
  description: The Competitive Intel API from Return Path — 7 operation(s) for competitive intel.
  name: Return Path Competitive Intel API
  slug: return-path-competitive-intel-api
- baseURL: https://api.everest.validity.com/api
  baseurl_source: declared
  description: The Engagement API from Return Path — 35 operation(s) for engagement.
  name: Return Path Engagement API
  slug: return-path-engagement-api
- baseURL: https://api.everest.validity.com/api
  baseurl_source: declared
  description: The Inbox Placement API from Return Path — 17 operation(s) for inbox placement.
  name: Return Path Inbox Placement API
  slug: return-path-inbox-placement-api
- baseURL: https://api.everest.validity.com/api
  baseurl_source: declared
  description: The Infrastructure (DMARC) API from Return Path — 10 operation(s) for infrastructure (dmarc).
  name: Return Path Infrastructure (DMARC) API
  slug: return-path-infrastructure-dmarc-api
- baseURL: https://api.everest.validity.com/api
  baseurl_source: declared
  description: The Legacy API (1.0) API from Return Path — 6 operation(s) for legacy api (1.0).
  name: Return Path Legacy API (1.0) API
  slug: return-path-legacy-api-1-0-api
- baseURL: https://api.everest.validity.com/api
  baseurl_source: declared
  description: The List Validation API from Return Path — 6 operation(s) for list validation.
  name: Return Path List Validation API
  slug: return-path-list-validation-api
- baseURL: https://api.everest.validity.com/api
  baseurl_source: declared
  description: The Reputation API from Return Path — 18 operation(s) for reputation.
  name: Return Path Reputation API
  slug: return-path-reputation-api
- baseURL: https://api.everest.validity.com/api
  baseurl_source: declared
  description: The View Time Optimization API from Return Path — 4 operation(s) for view time optimization.
  name: Return Path View Time Optimization API
  slug: return-path-view-time-optimization-api
artifact_total: 23
asyncapis:
- description: ''
  name: Return Path Webhooks
  slug: return-path-webhooks
common:
- group: other
  href: https://artifacts.apis.io/return-path/overlays/return-path-everest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/return-path-everest-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.returnpath.com/
- group: other
  title: ''
  type: Product
  url: https://www.validity.com/capabilities/engage-inbox-placement-and-deliverability/
- group: company
  title: ''
  type: Blog
  url: https://www.validity.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://knowledge.validity.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.validity.com/hc/en-us
- group: operate
  title: ''
  type: Community
  url: https://mycommunity.validity.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.validity.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.validity.com/legal/terms-of-service/
- group: start
  title: Everest API developer portal
  type: DeveloperPortal
  url: https://developer.everest.validity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.everest.validity.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.everest.validity.com/
- group: build
  title: Everest by Validity public Postman workspace
  type: Postman
  url: https://www.postman.com/two50okay/workspace/everest-by-validity-s-public-workspace/overview
- group: start
  title: Everest sign in
  type: Login
  url: https://everest.validity.com/login
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.validity.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.validity.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.validity.com/
- group: auth
  href: https://artifacts.apis.io/return-path/security/return-path-trust-center.yml
  title: Trust Center (artifact)
  type: TrustCenter
  url: security/return-path-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/return-path/security/return-path-trust-center.yml
  title: Published compliance program (SOC 2, ISO 27001/27701)
  type: Compliance
  url: security/return-path-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/return-path/security/return-path-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/return-path-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/return-path/security/return-path-vulnerability-disclosure.yml
  title: Security contact / disclosure
  type: Security
  url: security/return-path-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/return-path/security/return-path-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/return-path-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/return-path/authentication/return-path-authentication.yml
  title: ''
  type: Authentication
  url: authentication/return-path-authentication.yml
- group: design
  href: https://artifacts.apis.io/return-path/conventions/return-path-conventions.yml
  title: ''
  type: Conventions
  url: conventions/return-path-conventions.yml
- group: design
  href: https://artifacts.apis.io/return-path/errors/return-path-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/return-path-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/return-path/rate-limits/return-path-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/return-path-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/return-path/plans/return-path-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/return-path-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/return-path/lifecycle/return-path-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/return-path-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/return-path/asyncapi/return-path-webhooks.yml
  title: Everest Universal Endpoint webhook surface
  type: Webhooks
  url: asyncapi/return-path-webhooks.yml
- group: design
  href: https://artifacts.apis.io/return-path/data-model/return-path-data-model.yml
  title: ''
  type: DataModel
  url: data-model/return-path-data-model.yml
- group: design
  href: https://artifacts.apis.io/return-path/conformance/return-path-conformance.yml
  title: ''
  type: Conformance
  url: conformance/return-path-conformance.yml
- group: build
  href: https://artifacts.apis.io/return-path/packages/return-path-packages.yml
  title: ''
  type: Packages
  url: packages/return-path-packages.yml
- group: agent
  href: https://artifacts.apis.io/return-path/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/return-path/llms/return-path-llms.txt
  title: llms.txt served by validity.com, the host that now serves Return Path
  type: LLMsTxt
  url: llms/return-path-llms.txt
created: '2026-07-17'
description: Return Path is an email-deliverability and inbox-intelligence brand that pioneered sender reputation, inbox-placement monitoring, and email fraud protection for marketers and email senders. Founded in 1999 and backed by Sapphire Ventures and Union Square Ventures, Return Path was acquired by Validity in 2019 and now ships as the Validity Everest email-success platform; returnpath.com 301-redirects to validity.com. The platform draws on signals from billions of global mailboxes to measure inbox placement, sender reputation, and deliverability across major mailbox providers. The Return Path product line's surviving API surface is the Everest API at api.everest.validity.com — 170 published operations across inbox placement, sender reputation and Sender Score, blocklist and spam-trap monitoring, DMARC infrastructure reporting, engagement analytics, list validation and certification. Validity publishes no OpenAPI, but it does publish a complete public Postman collection at developer.everest.validity.com,
  which is the machine-readable contract this profile is built from.
finops:
- has_sources: true
  method: derived
  name: Return Path Finops
  primary_unit: ''
  service_category: ''
  slug: return-path-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/return-path.png
layout: provider
modified: '2026-08-13'
name: Return Path
nav: Providers
network: true
overview: 'Return Path is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Account Services API, Apps & Integrations API, Certification API, and 8 more. Tagged areas include Company, MarTech, Email, Email Deliverability, and Email Marketing.


  The Return Path catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Return Path''s developer surface includes engineering blog, support, documentation, API reference, authentication, and 29 more developer resources.'
plans:
- name: Return Path Plans Pricing
  plan_count: 0
  slug: return-path-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Return Path Rate Limits
  slug: return-path-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Return Path API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: return-path-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.99
  coverage:
    artifact_dirs: 29
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 26.3
    developer_ergonomics: 50.6
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 42.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/return-path/return-path-2026-08-17T081538.png
security:
- kind: authentication
  name: Return Path Authentication
  slug: return-path-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Return Path Domain Security
  slug: return-path-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Return Path Vulnerability Disclosure
  slug: return-path-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Return Path Trust Center
  slug: return-path-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 27701, GDPR, CCPA, EU-US Data Privacy Framework, Microsoft SSPA, Standard Contractual Clauses
skill_count: 3
skills:
- name: Audit a domain's email authentication and DMARC posture
  slug: return-path-audit-email-authentication
  url: https://artifacts.apis.io/return-path/skills/return-path-audit-email-authentication.md
- name: Diagnose an inbox placement drop
  slug: return-path-diagnose-inbox-placement
  url: https://artifacts.apis.io/return-path/skills/return-path-diagnose-inbox-placement.md
- name: Set up and monitor sender reputation
  slug: return-path-monitor-sender-reputation
  url: https://artifacts.apis.io/return-path/skills/return-path-monitor-sender-reputation.md
slug: return-path
tags:
- Company
- MarTech
- Email
- Email Deliverability
- Email Marketing
- Sender Reputation
- Inbox Placement
- Deliverability
- DMARC
- Email Authentication
- Email Verification
- Analytics
website: https://www.returnpath.com/
---
