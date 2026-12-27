---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Telkomsel Agentic Access
  operation_count: 27
  slug: telkomsel-agentic-access
  summary_line: 27 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.digitalcore.telkomsel.com
  baseurl_source: declared
  description: Register customer consent required by subscriber-data products.
  name: Telkomsel Consent Management API
  slug: telkomsel-consent-management-api
- baseURL: https://api.digitalcore.telkomsel.com
  baseurl_source: declared
  description: NIK/MSISDN pairing, KTP matching, and general ID verification against SIM-registration data.
  name: Telkomsel Identity Verification API
  slug: telkomsel-identity-verification-api
- baseURL: https://api.digitalcore.telkomsel.com
  baseurl_source: declared
  description: Location verification scoring and last known location.
  name: Telkomsel Location API
  slug: telkomsel-location-api
- baseURL: https://api.digitalcore.telkomsel.com
  baseurl_source: declared
  description: Telco-data scores - tScore, generic telco score, SES, interest, lifestyle, loyalist.
  name: Telkomsel Scoring and Insights API
  slug: telkomsel-scoring-and-insights-api
- baseURL: https://api.digitalcore.telkomsel.com
  baseurl_source: declared
  description: SIM swap detection - marketplace SIM Swap v2 and the CAMARA-style /sim-swap/v0 API with CIBA auth.
  name: Telkomsel SIM Swap API
  slug: telkomsel-sim-swap-api
- baseURL: https://api.digitalcore.telkomsel.com
  baseurl_source: declared
  description: Application-to-person SMS - regular and premium sends plus delivery-status polling.
  name: Telkomsel SMS API
  slug: telkomsel-sms-api
- baseURL: https://api.digitalcore.telkomsel.com
  baseurl_source: declared
  description: MSISDN state - active status, subscriber type, roaming, call forwarding, recycled numbers.
  name: Telkomsel Subscriber Check API
  slug: telkomsel-subscriber-check-api
- baseURL: https://api.digitalcore.telkomsel.com
  baseurl_source: declared
  description: USSD broadcast messaging and delivery status.
  name: Telkomsel USSD API
  slug: telkomsel-ussd-api
artifact_total: 23
collections:
- collection_type: open
  name: Telkomsel DigiHub APIs Consent Management API
  slug: open-telkomsel-consent-management-api
- collection_type: open
  name: Telkomsel DigiHub APIs Consent Management Identity Verification API
  slug: open-telkomsel-identity-verification-api
- collection_type: open
  name: Telkomsel DigiHub APIs Consent Management Location API
  slug: open-telkomsel-location-api
- collection_type: open
  name: Telkomsel DigiHub APIs Consent Management Scoring and Insights API
  slug: open-telkomsel-scoring-and-insights-api
- collection_type: open
  name: Telkomsel DigiHub APIs Consent Management SIM Swap API
  slug: open-telkomsel-sim-swap-api
- collection_type: open
  name: Telkomsel DigiHub APIs Consent Management SMS API
  slug: open-telkomsel-sms-api
- collection_type: open
  name: Telkomsel DigiHub APIs Consent Management Subscriber Check API
  slug: open-telkomsel-subscriber-check-api
- collection_type: open
  name: Telkomsel DigiHub APIs Consent Management USSD API
  slug: open-telkomsel-ussd-api
common:
- group: other
  href: https://artifacts.apis.io/telkomsel/capabilities/telkomsel-capability-edges.yml
  title: Telkomsel Business Capability Map
  type: CapabilityMap
  url: capabilities/telkomsel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/telkomsel/agentic-access/telkomsel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/telkomsel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/telkomsel/security/telkomsel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telkomsel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/telkomsel/authentication/telkomsel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telkomsel-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/telkomsel
- group: company
  title: ''
  type: Website
  url: https://www.telkomsel.com/en
- group: start
  title: ''
  type: Portal
  url: https://digihub.telkomsel.com
- group: docs
  title: ''
  type: Documentation
  url: https://digihub.telkomsel.com/documentation
- group: auth
  title: ''
  type: Authentication
  url: https://digihub.telkomsel.com/documentation/consumer-guide/api-authentication
- group: commercial
  href: https://artifacts.apis.io/telkomsel/plans/telkomsel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telkomsel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/telkomsel/rate-limits/telkomsel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/telkomsel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/telkomsel/finops/telkomsel-finops.yml
  title: ''
  type: FinOps
  url: finops/telkomsel-finops.yml
created: '2026-07-11'
description: Telkomsel (PT Telekomunikasi Selular) is Indonesia's largest mobile network operator. Through DigiHub (digihub.telkomsel.com), its API marketplace, Telkomsel exposes network and subscriber APIs to developers and enterprises - A2P SMS and USSD messaging, subscriber status checks, identity verification (NIK/KTP matching), location verification, SIM swap detection (including a CAMARA-style API), consent management, and telco-data scoring products. Telkomsel is a GSMA Open Gateway participant, launching Number Verify, SIM Swap, and Device Location network APIs alongside the other Indonesian carriers, and partners with Vonage to distribute its network APIs globally. Access requires a DigiHub account; plans range from free sandbox trials and prepaid quota packages to enterprise tier and pay-as-you-use contracts.
finops:
- has_sources: true
  method: generated
  name: Telkomsel Finops
  primary_unit: ''
  service_category: Integration and Communication
  slug: telkomsel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telkomsel.png
layout: provider
modified: '2026-07-11'
name: Telkomsel
nav: Providers
network: true
overview: 'Telkomsel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Consent Management API, Identity Verification API, Location API, and 5 more. Tagged areas include Telecommunications, Indonesia, SMS, Mobile Network, and CPaaS.


  The Telkomsel catalog on APIs.io includes 1 Spectral governance ruleset.


  Telkomsel''s developer surface includes authentication, developer portal, documentation, and 9 more developer resources.'
plans:
- name: Telkomsel Plans Pricing
  plan_count: 4
  slug: telkomsel-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 4
  name: Telkomsel Rate Limits
  slug: telkomsel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Telkomsel API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 4
  slug: telkomsel-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.99
      facet: regulatory
      mean: 20.4
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.11
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/telkomsel/telkomsel-2026-09-02T162747.png
security:
- kind: authentication
  name: Telkomsel Authentication
  slug: telkomsel-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Telkomsel Domain Security
  slug: telkomsel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: telkomsel
tags:
- Telecommunications
- Indonesia
- SMS
- Mobile Network
- CPaaS
- Network APIs
- Identity Verification
website: https://www.telkomsel.com/en
---
