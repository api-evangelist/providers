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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sonicwall/security/sonicwall-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sonicwall-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sonicwall/security/sonicwall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonicwall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sonicwall.com
- group: start
  title: ''
  type: Portal
  url: https://www.sonicwall.com/products
- group: docs
  title: ''
  type: Documentation
  url: https://www.sonicwall.com/support/technical-documentation
- group: docs
  title: SonicOS API Reference
  type: Documentation
  url: https://www.sonicwall.com/support/technical-documentation/sonicwall-sonicos-api
- group: docs
  title: Capture ATP
  type: Documentation
  url: https://www.sonicwall.com/products/firewalls/security-services/capture-advanced-threat-protection
- group: docs
  title: Cloud Secure Edge
  type: Documentation
  url: https://www.sonicwall.com/products/cloud-secure-edge
- group: docs
  title: NSv Virtual Firewalls
  type: Documentation
  url: https://www.sonicwall.com/products/firewalls/virtual
- group: other
  title: TZ Series Firewalls
  type: Product
  url: https://www.sonicwall.com/products/firewalls/entry-level
- group: other
  title: NSa Series Firewalls
  type: Product
  url: https://www.sonicwall.com/products/firewalls/mid-range
- group: other
  title: NSsp Series Firewalls
  type: Product
  url: https://www.sonicwall.com/products/firewalls/high-end
- group: operate
  title: ''
  type: Support
  url: https://www.sonicwall.com/support
- group: operate
  title: ''
  type: Community
  url: https://community.sonicwall.com/
- group: start
  title: MySonicWall Account
  type: Signup
  url: https://www.mysonicwall.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sonicwall.com/
- group: auth
  title: PSIRT
  type: SecurityAdvisory
  url: https://psirt.global.sonicwall.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.sonicwall.com/en-us/
- group: other
  title: SonicWall Capture Labs
  type: ThreatIntelligence
  url: https://securitynews.sonicwall.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sonicwall.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sonicwall.com/legal/sonicwall-end-user-product-agreement
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.sonicwall.com/legal
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sonicwall
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sonicwall
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/sonicwallinc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sonicwall
- group: build
  title: Capture API Python Client
  type: SDKs
  url: https://github.com/sonicwall/sonicwall-capture-api-python
- group: build
  title: Capture API Node.js Client
  type: SDKs
  url: https://github.com/sonicwall/sonicwall-capture-api-node
- group: build
  title: Capture API PHP Client
  type: SDKs
  url: https://github.com/sonicwall/sonicwall-capture-api-php
- group: build
  title: SonicOS Automation Scripts
  type: Tools
  url: https://github.com/sonicwall/sonicos-automation
- group: build
  title: Capture Client RMM Integrations
  type: Tools
  url: https://github.com/sonicwall/sonicwall-captureclient-rmm
- group: build
  title: NSv AWS CloudFormation Templates
  type: InfrastructureAsCode
  url: https://github.com/sonicwall/sonicwall-nsv-aws-cf-templates
- group: build
  title: NSv Azure Resource Manager Templates
  type: InfrastructureAsCode
  url: https://github.com/sonicwall/sonicwall-nsv-azure-templates
- group: company
  title: ''
  type: Partners
  url: https://www.sonicwall.com/partners
- group: learn
  title: SonicWall University
  type: Training
  url: https://www.sonicwall.com/partners/sonicwall-university
created: '2026-05-25'
description: SonicWall is a Milpitas, California cybersecurity company that has been defending small and medium-sized businesses, enterprises, and managed service providers from cyber crime for more than 25 years. The company builds network security firewalls, secure access service edge (SASE) offerings, cloud email security, endpoint protection, and managed detection and response services. The SonicOS operating system that runs on TZ, NSa, NSsp, and NSv next-generation firewalls exposes an on-device REST API (SonicOS API) for configuration, monitoring, and policy management, but SonicWall does not publish a centralized OpenAPI specification — API documentation is shipped per SonicOS release as HTML and PDF reference manuals at sonicwall.com/support. SonicWall additionally operates the Capture Advanced Threat Protection (Capture ATP) cloud sandbox API and the Cloud Secure Edge (CSE) management surface, with reference SDKs in Node.js, Python, and PHP published in the github.com/sonicwall
  organization. The company also publishes CloudFormation and Azure Resource Manager templates for deploying NSv virtual firewalls. SonicWall's revenue model is firewall hardware sales, security service subscriptions, cloud security subscriptions, and managed services — there is no public consumer developer program or self-service signup for the firewall APIs (the SonicOS API is accessed against the customer's own firewall device).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sonicwall.png
layout: provider
modified: '2026-05-25'
name: SonicWall
nav: Providers
network: true
overview: 'SonicWall is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Network Security, Firewall, Next-Generation Firewall, and Intrusion Prevention.


  SonicWall''s developer surface includes developer portal, documentation, support, signup flow, engineering blog, YouTube channel, tooling, and 28 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sonicwall/sonicwall-2026-06-20T194209.png
security:
- kind: domain-security
  name: SonicWall Domain Security
  slug: sonicwall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SonicWall Trust Center
  slug: sonicwall-trust-center
  summary_line: SOC 2, FIPS 140
slug: sonicwall
tags:
- Cybersecurity
- Network Security
- Firewall
- Next-Generation Firewall
- Intrusion Prevention
- VPN
- SD-WAN
- SASE
- Cloud Secure Edge
- Zero Trust
- Endpoint Security
- Email Security
- Cloud Email Security
- Managed Detection and Response
- MSSP
- Sandbox
- Capture ATP
- SonicOS
- Small Business
website: https://www.sonicwall.com
---
