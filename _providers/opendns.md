---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: auth
  href: https://artifacts.apis.io/opendns/security/opendns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opendns-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opendns.com/
- group: start
  title: ''
  type: SignUp
  url: https://signup.opendns.com/homefree/
- group: start
  title: ''
  type: Login
  url: https://login.opendns.com/
- group: operate
  title: ''
  type: Support
  url: https://community.cisco.com/t5/opendns/bd-p/openDNS
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opendns.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://umbrella.cisco.com/terms/
- group: other
  href: https://artifacts.apis.io/opendns/privacy/opendns-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opendns-privacy-policy.yml
created: '2026-07-17'
description: OpenDNS is a cloud-delivered recursive DNS and internet security service founded in 2005 and acquired by Cisco in 2015, where its enterprise capabilities now form the foundation of the Cisco Umbrella platform. OpenDNS continues to offer free consumer products - OpenDNS Home and OpenDNS Family Shield - providing recursive DNS resolution, phishing and malware blocking, and content filtering with parental controls across every device on a home network, all managed through the OpenDNS dashboard. Enterprise DNS-layer security, secure web gateway, and the Investigate threat-intelligence API have migrated to Cisco Umbrella (umbrella.cisco.com). Added to the API Evangelist network as a Greylock portfolio company in the cybersecurity sector.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opendns.png
layout: provider
modified: '2026-07-20'
name: OpenDNS
nav: Providers
network: true
overview: 'OpenDNS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, DNS, Security, and Content Filtering.


  OpenDNS''s developer surface includes signup flow, support, and 7 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opendns/opendns-2026-08-07T190546.png
security:
- kind: domain-security
  name: OpenDNS Domain Security
  slug: opendns-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: opendns
tags:
- Company
- Cybersecurity
- DNS
- Security
- Content Filtering
- Threat Intelligence
- Networking
- Cisco
website: https://www.opendns.com/
---
