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
  href: https://artifacts.apis.io/bluecoat-symantec/hosts/bluecoat-symantec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluecoat-symantec-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluecoat-symantec/vendors/bluecoat-symantec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluecoat-symantec-vendors.yml
- group: build
  href: https://artifacts.apis.io/bluecoat-symantec/packages/bluecoat-symantec-packages.yml
  title: ''
  type: SDKs
  url: packages/bluecoat-symantec-packages.yml
- group: build
  href: https://artifacts.apis.io/bluecoat-symantec/packages/bluecoat-symantec-packages.yml
  title: ''
  type: Packages
  url: packages/bluecoat-symantec-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://community.broadcom.com/register
- group: auth
  title: ''
  type: Security
  url: https://www.broadcom.com/products/mainframe/security
- group: other
  title: ''
  type: Leadership
  url: https://www.broadcom.com/products/cybersecurity/endpoint/management/it-management-suite
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Broadcom
- group: other
  title: Symantec
  type: ParentCompany
  url: https://apis.io/providers/symantec/
- group: auth
  href: https://artifacts.apis.io/bluecoat-symantec/security/bluecoat-symantec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluecoat-symantec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.broadcom.com/products/cybersecurity/network/web-protection/cloud-secure-web-gateway
- group: operate
  title: ''
  type: StatusPage
  url: https://status.broadcom.com/
- group: start
  title: ''
  type: Portal
  url: https://techdocs.broadcom.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://techdocs.broadcom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.broadcom.com/
- group: operate
  title: ''
  type: Support
  url: https://www.broadcom.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.broadcom.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.broadcom.com/company/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.broadcom.com/company/legal/privacy-policy
- group: other
  href: https://artifacts.apis.io/bluecoat-symantec/privacy/bluecoat-symantec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluecoat-symantec-privacy-policy.yml
coverage:
  checked: '2026-11-25'
  detail: Blue Coat's Cloud Web Security REST API reference on developer.broadcom.com now renders Broadcom's 'page couldn't be found' error, and no OpenAPI, llms.txt or MCP surface is published for Cloud SWG/ProxySG on any Broadcom host probed (techdocs /mcp answers 403).
  evidence:
  - status: 404
    url: https://developer.broadcom.com/xapis/cloud-web-security-rest-api/v1.0
  - status: 403
    url: https://techdocs.broadcom.com/mcp
  - status: 200
    url: https://www.broadcom.com/products/cybersecurity/network/web-protection/cloud-secure-web-gateway
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Blue Coat Systems was a web-security and network-forensics vendor best known for its ProxySG secure web gateway appliances, SSL Visibility, WebPulse/Global Intelligence Network threat intelligence, and cloud web security (the Web Security Service). Bain Capital led a consortium that took Blue Coat private in 2015; Symantec acquired the company in 2016, and Broadcom acquired Symantec's enterprise security business in 2019. Blue Coat's technology now ships inside Broadcom's Symantec Enterprise Cloud portfolio as Cloud Secure Web Gateway (Cloud SWG), Secure Web Gateway (ProxySG/ASG), SSL Visibility, CASB (CloudSOC), and DLP. Product documentation and REST APIs are published on the Broadcom TechDocs portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bluecoat-symantec.png
layout: provider
modified: '2026-08-21'
name: Bluecoat (Symantec)
nav: Providers
network: true
overview: 'Bluecoat (Symantec) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Web Security, Secure Web Gateway, and Network Security.


  Bluecoat (Symantec)''s developer surface includes signup flow, developer portal, documentation, support, engineering blog, and 15 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 21.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.8
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 32.6
    discoverability: 50.0
    operational_transparency: 28.6
  previous_composite: 21.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluecoat-symantec/bluecoat-symantec-2026-07-25T203444.png
security:
- kind: domain-security
  name: Bluecoat (Symantec) Domain Security
  slug: bluecoat-symantec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bluecoat-symantec
tags:
- Company
- Security
- Web Security
- Secure Web Gateway
- Network Security
- Threat Intelligence
- Cloud Security
- CASB
- DLP
website: https://www.broadcom.com/products/cybersecurity/network/web-protection/cloud-secure-web-gateway
---
