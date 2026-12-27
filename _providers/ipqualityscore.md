---
access_model:
  confidence: medium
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
  - security
  trial: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: IPQualityScore Agentic Access
  operation_count: 6
  slug: ipqualityscore-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.ipqualityscore.com/api/json
  baseurl_source: declared
  description: The Device Fingerprint API from IPQualityScore — 1 operation(s) for device fingerprint.
  name: IPQualityScore Device Fingerprint API
  slug: ipqualityscore-device-fingerprint-api
- baseURL: https://www.ipqualityscore.com/api/json
  baseurl_source: declared
  description: The Email Validation API from IPQualityScore — 1 operation(s) for email validation.
  name: IPQualityScore Email Validation API
  slug: ipqualityscore-email-validation-api
- baseURL: https://www.ipqualityscore.com/api/json
  baseurl_source: declared
  description: The IP Reputation API from IPQualityScore — 1 operation(s) for ip reputation.
  name: IPQualityScore IP Reputation API
  slug: ipqualityscore-ip-reputation-api
- baseURL: https://www.ipqualityscore.com/api/json
  baseurl_source: declared
  description: The Leaked Data API from IPQualityScore — 1 operation(s) for leaked data.
  name: IPQualityScore Leaked Data API
  slug: ipqualityscore-leaked-data-api
- baseURL: https://www.ipqualityscore.com/api/json
  baseurl_source: declared
  description: The Phone Validation API from IPQualityScore — 1 operation(s) for phone validation.
  name: IPQualityScore Phone Validation API
  slug: ipqualityscore-phone-validation-api
- baseURL: https://www.ipqualityscore.com/api/json
  baseurl_source: declared
  description: The URL Scanner API from IPQualityScore — 1 operation(s) for url scanner.
  name: IPQualityScore URL Scanner API
  slug: ipqualityscore-url-scanner-api
artifact_total: 20
collections:
- collection_type: open
  name: IPQualityScore Device Fingerprint API
  slug: open-ipqualityscore-device-fingerprint-api
- collection_type: open
  name: IPQualityScore Device Fingerprint Email Validation API
  slug: open-ipqualityscore-email-validation-api
- collection_type: open
  name: IPQualityScore Device Fingerprint IP Reputation API
  slug: open-ipqualityscore-ip-reputation-api
- collection_type: open
  name: IPQualityScore Device Fingerprint Leaked Data API
  slug: open-ipqualityscore-leaked-data-api
- collection_type: open
  name: IPQualityScore Device Fingerprint Phone Validation API
  slug: open-ipqualityscore-phone-validation-api
- collection_type: open
  name: IPQualityScore Device Fingerprint URL Scanner API
  slug: open-ipqualityscore-url-scanner-api
- collection_type: open
  name: IPQualityScore API
  slug: open-ipqualityscore
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ipqualityscore.com/articles
- group: agent
  href: https://artifacts.apis.io/ipqualityscore/agentic-access/ipqualityscore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ipqualityscore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ipqualityscore/security/ipqualityscore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipqualityscore-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ipqualityscore/authentication/ipqualityscore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ipqualityscore-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IPQualityScore
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ipqualityscore
- group: company
  title: ''
  type: Website
  url: https://www.ipqualityscore.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.ipqualityscore.com/documentation/overview
- group: commercial
  href: https://artifacts.apis.io/ipqualityscore/plans/ipqualityscore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ipqualityscore-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ipqualityscore/rate-limits/ipqualityscore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ipqualityscore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ipqualityscore/finops/ipqualityscore-finops.yml
  title: ''
  type: FinOps
  url: finops/ipqualityscore-finops.yml
created: '2026-06-25'
description: IPQualityScore (IPQS) provides real-time fraud prevention and threat intelligence APIs covering proxy/VPN/Tor and IP reputation scoring, email and phone validation, malicious URL and domain scanning, device fingerprinting, transaction risk scoring, and dark-web leaked-data checks. All endpoints are delivered as a simple REST/JSON interface with the API key passed in the request path.
finops:
- has_sources: true
  method: generated
  name: IPQualityScore Finops
  primary_unit: ''
  service_category: Identity and Security
  slug: ipqualityscore-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ipqualityscore.png
layout: provider
modified: '2026-10-06'
name: IPQualityScore
nav: Providers
network: true
overview: 'IPQualityScore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Device Fingerprint API, Email Validation API, IP Reputation API, and 3 more. Tagged areas include Fraud Prevention, IP Reputation, Proxy Detection, Email Verification, and Threat Intelligence.


  The IPQualityScore catalog on APIs.io includes 1 Spectral governance ruleset.


  IPQualityScore''s developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: IPQualityScore Plans Pricing
  plan_count: 5
  slug: ipqualityscore-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: IPQualityScore Rate Limits
  slug: ipqualityscore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: IPQualityScore API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: ipqualityscore-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.31
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ipqualityscore/ipqualityscore-2026-07-25T222839.png
security:
- kind: authentication
  name: IPQualityScore Authentication
  slug: ipqualityscore-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IPQualityScore Domain Security
  slug: ipqualityscore-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ipqualityscore
tags:
- Fraud Prevention
- IP Reputation
- Proxy Detection
- Email Verification
- Threat Intelligence
website: https://www.ipqualityscore.com
---
