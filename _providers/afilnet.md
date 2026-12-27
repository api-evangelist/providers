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
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Afilnet's HTTP API, a single endpoint addressed by class and method query parameters, for sending bulk and scheduled SMS, certified SMS with delivery certificates, text-to-voice calls, one-time-passwo
  name: Afilnet API
  slug: afilnet-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/afilnet/conventions/afilnet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/afilnet-conventions.yml
- group: auth
  href: https://artifacts.apis.io/afilnet/authentication/afilnet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/afilnet-authentication.yml
- group: design
  href: https://artifacts.apis.io/afilnet/errors/afilnet-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/afilnet-error-codes.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.afilnet.com/docs/Terminos.pdf
- group: build
  href: https://artifacts.apis.io/afilnet/integrations/afilnet-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/afilnet-integration-edges.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.afilnet.com/en/trust-center/
- group: other
  href: https://artifacts.apis.io/afilnet/hosts/afilnet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/afilnet-hosts.yml
- group: build
  href: https://artifacts.apis.io/afilnet/packages/afilnet-packages.yml
  title: ''
  type: SDKs
  url: packages/afilnet-packages.yml
- group: build
  href: https://artifacts.apis.io/afilnet/packages/afilnet-packages.yml
  title: ''
  type: Packages
  url: packages/afilnet-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.afilnet.com/en/client/register/
- group: auth
  title: ''
  type: Security
  url: https://www.afilnet.com/en/solutions/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Afilnet
- group: auth
  href: https://artifacts.apis.io/afilnet/security/afilnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afilnet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.afilnet.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://www.afilnet.com/en/api/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.afilnet.com/en/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.afilnet.com/en/bulk-sms/price/
- group: operate
  title: ''
  type: Support
  url: https://www.afilnet.com/en/support/
- group: start
  title: ''
  type: Login
  url: https://www.afilnet.com/en/client/access/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.afilnet.com/en/privacy-policy/
created: '2026-10-19'
description: Afilnet offers a cloud communications platform for enterprises, enabling bulk SMS campaigns, automated voice calls, certified email and SMS, two‑factor authentication, and web chat integration. Through a RESTful API developers can manage messaging, certification, and compliance‑grade communications across channels such as WhatsApp Business, email marketing, and landing‑page forms. The service includes pricing plans, a developer portal with API documentation, and tools for digital signatures and contract creation, targeting businesses that need reliable, auditable messaging solutions.
layout: provider
modified: '2026-12-02'
name: Afilnet
nav: Providers
network: true
overview: 'Afilnet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Communications, SMS, Voice, and Email.


  Afilnet''s developer surface includes authentication, signup flow, documentation, pricing, support, and 15 more developer resources.'
random_paper: 19
rate_limits:
- limit_count: 0
  name: Afilnet Rate Limits
  slug: afilnet-rate-limits
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 20.4
      score: 21.7
      weight: 0.15
    base: 26.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.58
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 62.5
    operational_transparency: 14.3
  previous_composite: 26.6
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/afilnet/afilnet-2026-11-03T120329.png
security:
- kind: authentication
  name: Afilnet Authentication
  slug: afilnet-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Afilnet Domain Security
  slug: afilnet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: afilnet
tags:
- Company
- Communications
- SMS
- Voice
- Email
- Two Factor
website: https://www.afilnet.com/en/
---
