---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Africa's Talking Agentic Access
  operation_count: 14
  slug: africastalking-agentic-access
  summary_line: 14 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.africastalking.com/version1
  baseurl_source: declared
  description: Distribute mobile airtime to recipients.
  name: Africa's Talking Airtime API
  slug: africastalking-airtime-api
- baseURL: https://api.africastalking.com/version1
  baseurl_source: declared
  description: Disburse mobile data bundles to recipients.
  name: Africa's Talking Mobile Data API
  slug: africastalking-mobile-data-api
- baseURL: https://api.africastalking.com/version1
  baseurl_source: declared
  description: Mobile C2B checkout, B2C, and B2B mobile money transfers.
  name: Africa's Talking Payments API
  slug: africastalking-payments-api
- baseURL: https://api.africastalking.com/version1
  baseurl_source: declared
  description: Premium SMS subscriptions and checkout tokens.
  name: Africa's Talking Premium SMS API
  slug: africastalking-premium-sms-api
- baseURL: https://api.africastalking.com/version1
  baseurl_source: declared
  description: Send single and bulk SMS and fetch inbox messages.
  name: Africa's Talking SMS API
  slug: africastalking-sms-api
- baseURL: https://api.africastalking.com/version1
  baseurl_source: declared
  description: Outbound calls, transfers, queue status, and media upload.
  name: Africa's Talking Voice API
  slug: africastalking-voice-api
artifact_total: 20
collections:
- collection_type: open
  name: Africa's Talking Airtime API
  slug: open-africastalking-airtime-api
- collection_type: open
  name: Africa's Talking Airtime Mobile Data API
  slug: open-africastalking-mobile-data-api
- collection_type: open
  name: Africa's Talking Airtime Payments API
  slug: open-africastalking-payments-api
- collection_type: open
  name: Africa's Talking Airtime Premium SMS API
  slug: open-africastalking-premium-sms-api
- collection_type: open
  name: Africa's Talking Airtime SMS API
  slug: open-africastalking-sms-api
- collection_type: open
  name: Africa's Talking Airtime Voice API
  slug: open-africastalking-voice-api
- collection_type: open
  name: Africa's Talking API
  slug: open-africastalking
common:
- group: company
  title: ''
  type: Blog
  url: https://africastalking.com/blog
- group: other
  href: https://artifacts.apis.io/africastalking/capabilities/africastalking-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/africastalking-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/africastalking/agentic-access/africastalking-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/africastalking-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/africastalking/security/africastalking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/africastalking-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/africastalking/authentication/africastalking-authentication.yml
  title: ''
  type: Authentication
  url: authentication/africastalking-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AfricasTalkingLtd
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/africa-s-talking
- group: company
  title: ''
  type: Website
  url: https://africastalking.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.africastalking.com
- group: commercial
  href: https://artifacts.apis.io/africastalking/plans/africastalking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/africastalking-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/africastalking/rate-limits/africastalking-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/africastalking-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/africastalking/finops/africastalking-finops.yml
  title: ''
  type: FinOps
  url: finops/africastalking-finops.yml
created: '2026-06-20'
description: Africa's Talking is a pan-African communications platform that exposes a unified set of REST APIs for SMS, USSD, Voice, Airtime, Mobile Data, and Payments. Developers authenticate with an apiKey and username and reach mobile subscribers across Kenya, Nigeria, Uganda, Tanzania, Rwanda, and other African markets through carrier integrations.
finops:
- has_sources: true
  method: generated
  name: Africa's Talking Finops
  primary_unit: ''
  service_category: Communications
  slug: africastalking-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/africastalking.png
layout: provider
modified: '2026-10-06'
name: Africa's Talking
nav: Providers
network: true
overview: 'Africa''s Talking publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Airtime API, Mobile Data API, Payments API, and 3 more. Tagged areas include Communications, SMS, USSD, Voice, and Airtime.


  The Africa''s Talking catalog on APIs.io includes 1 Spectral governance ruleset.


  Africa''s Talking''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Africa's Talking Plans Pricing
  plan_count: 2
  slug: africastalking-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Africa's Talking Rate Limits
  slug: africastalking-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Africa's Talking API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: africastalking-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 20.4
      score: 5.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.13
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 53.6
    developer_ergonomics: 15.5
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 24.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/africastalking/africastalking-2026-06-20T165713.png
security:
- kind: authentication
  name: Africa's Talking Authentication
  slug: africastalking-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Africa's Talking Domain Security
  slug: africastalking-domain-security
  summary_line: TLSv1.3 · DMARC
slug: africastalking
tags:
- Communications
- SMS
- USSD
- Voice
- Airtime
- Mobile Data
- Payments
- Africa
website: https://africastalking.com
---
