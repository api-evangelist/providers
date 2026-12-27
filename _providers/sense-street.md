---
access_model:
  confidence: high
  label: Enterprise · Approval required
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - https://www.sensestreet.com/contact
  - https://docs.sensestreet.com/implementation-data-requirements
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
api_count: 2
apis:
- description: The enterprise REST API. Callers upload files of broker conversations for asynchronous processing and retrieve the extracted RFQs once parsing completes, or call the prediction operations synchronousl
  name: Sense Street Batch API
  slug: sense-street-batch-api
- description: Real-time streaming access to quotes and market activity extracted from broker conversations across multiple commodities. Customers subscribe to feeds such as oil, carbon, EMEA gas and US gas to recei
  name: Sense Street WebSocket API
  slug: sense-street-websocket-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://sensestreet.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sensestreet.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sensestreet.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sensestreet.com/batch-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sensestreet.com/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sensestreet
- group: operate
  title: ''
  type: Support
  url: https://sensestreet.com/contact
- group: company
  title: ''
  type: Blog
  url: https://sensestreet.com/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sensestreet.com/security-compliance/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://sensestreet.com/security-compliance/certifications
- group: auth
  href: https://artifacts.apis.io/sense-street/security/sense-street-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sense-street-trust-center.yml
- group: design
  href: https://artifacts.apis.io/sense-street/conformance/sense-street-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sense-street-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sense-street/security/sense-street-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sense-street-domain-security.yml
- group: build
  href: https://artifacts.apis.io/sense-street/packages/sense-street-packages.yml
  title: ''
  type: Packages
  url: packages/sense-street-packages.yml
- group: build
  href: https://artifacts.apis.io/sense-street/packages/sense-street-packages.yml
  title: ''
  type: SDKs
  url: packages/sense-street-packages.yml
- group: auth
  href: https://artifacts.apis.io/sense-street/authentication/sense-street-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sense-street-authentication.yml
- group: design
  href: https://artifacts.apis.io/sense-street/conventions/sense-street-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sense-street-conventions.yml
- group: design
  href: https://artifacts.apis.io/sense-street/data-model/sense-street-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sense-street-data-model.yml
- group: design
  href: https://artifacts.apis.io/sense-street/errors/sense-street-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sense-street-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sense-street/lifecycle/sense-street-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sense-street-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/sense-street/plans/sense-street-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sense-street-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sense-street/rate-limits/sense-street-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sense-street-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/sense-street/mcp/sense-street-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sense-street-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sense-street/llms/sense-street-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sense-street-llms.txt
- group: other
  href: https://artifacts.apis.io/sense-street/privacy/sense-street-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sense-street-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sense-street/compliance/sense-street-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sense-street-compliance.yml
created: '2026-07-17'
description: 'Sense Street provides production-grade AI workflow automation for capital markets, structuring unstructured OTC trading conversations in real time. Its platform connects to trading communication channels such as Bloomberg, Symphony, ICE and Eikon and extracts RFQs, orders, quotes and market sentiment from broker chat, delivering them to the desk through an AI-Enhanced Blotter and a Quotebook that feeds structured market data to algo models and alerts. The product supports multiple asset classes (Fixed Income, Commodities) and languages with claimed 95%+ precision. Sense Street ships a real REST API — a batch processing API under /api/v1 plus a WebSocket streaming API for commodity quote feeds — and publishes a first-party, actively maintained Python client to PyPI. The API contract itself is not public: the OpenAPI exists but is issued to customers, the documentation pages are listed publicly while their bodies require sign-in, and access requires a per-tenant host, VPN connectivity,
  allowlisted static IPs and a registered RSA key pair. Sense Street Limited is registered in London with an engineering office in Kraków, and is a portfolio company of Seedcamp and Speedinvest.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sense-street.png
layout: provider
modified: '2026-08-14'
name: Sense Street
nav: Providers
network: true
overview: 'Sense Street is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Capital Markets, Trading, Artificial Intelligence, and Fintech.


  Sense Street''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 20 more developer resources.'
plans:
- name: Sense Street Plans Pricing
  plan_count: 0
  slug: sense-street-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Sense Street Rate Limits
  slug: sense-street-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.4
      facet: regulatory
      mean: 20.6
      score: 23.3
      weight: 0.15
    base: 20.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.9
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 20.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sense-street/sense-street-2026-09-02T154849.png
security:
- kind: authentication
  name: Sense Street Authentication
  slug: sense-street-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Sense Street Domain Security
  slug: sense-street-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Sense Street Trust Center
  slug: sense-street-trust-center
  summary_line: SOC 2 Type II, ISO 27001, Data Protection Registration Certificate
slug: sense-street
tags:
- Company
- Capital Markets
- Trading
- Artificial Intelligence
- Fintech
- Conversation Intelligence
- OTC
- Market Data
- Natural Language Processing
- Commodities
- Fixed Income
website: https://sensestreet.com
---
