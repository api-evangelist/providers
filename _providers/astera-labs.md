---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/astera-labs/security/astera-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astera-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asteralabs.com/
- group: company
  title: ''
  type: Blog
  url: https://www.asteralabs.com/resources/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AsteraLabs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asteralabs.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asteralabs.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.asteralabs.com/resources/security/
- group: auth
  href: https://artifacts.apis.io/astera-labs/security/astera-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/astera-labs-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/astera-labs/llms/astera-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astera-labs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/astera-labs/terms/astera-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astera-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astera-labs/privacy/astera-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astera-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astera-labs/eligibility/astera-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astera-labs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/astera-labs/data-license/astera-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/astera-labs-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: The COSMOS Developer Kit page markets "a single, standardized API" for device control, telemetry and fleet management but ships a "Contact Us" button instead of a reference, and every supporting application note (Aries CScripts, IOMT, security, self-test) is released only through a document-request form that requires a company email address.
  evidence:
  - status: 200
    url: https://www.asteralabs.com/products/cosmos-dev-kit/
  - status: 200
    url: https://www.asteralabs.com/document-requests/
  - status: 404
    url: https://www.asteralabs.com/openapi.json
  reason: sales-gate
  state: gated
created: '2026-08-06'
description: 'Astera Labs, Inc. (NASDAQ: ALAB) is a semiconductor company building purpose-built connectivity solutions for rack-scale AI and cloud infrastructure. Its Intelligent Connectivity Platform spans the Aries PCIe/CXL Smart DSP Retimers, Smart Cable Modules and Smart Gearboxes, the Taurus Ethernet Smart Retimers and Smart Redrivers, the Leo CXL Smart Memory Controllers, and the Scorpio Smart Fabric Switches, all managed by COSMOS (COnnectivity System Management and Optimization Software). COSMOS is the software layer of the platform: firmware modules on the devices plus platform-level libraries that run on hosts and baseboard management controllers, exposing what Astera Labs describes as a single standardized API for device discovery, configuration, security attestation, firmware update, telemetry, link diagnostics, RAS testing, scripting and fleet management. That API surface is an on-premises host/BMC SDK rather than a public web API: the COSMOS Developer Kit is offered through
  a "Contact Us" motion and the supporting application notes are released through a document-request form, so no public API reference or machine-readable specification is published.'
image: https://www.asteralabs.com/wp-content/uploads/2025/09/ALAB_OGImage.jpg
layout: provider
modified: '2026-08-06'
name: Astera Labs
nav: Providers
network: true
overview: 'Astera Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Hardware, AI Infrastructure, and Data Center.


  Astera Labs'' developer surface includes engineering blog and 12 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 13.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.66
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astera-labs/astera-labs-2026-08-07T161810.png
security:
- kind: domain-security
  name: Astera Labs Domain Security
  slug: astera-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Astera Labs Vulnerability Disclosure
  slug: astera-labs-vulnerability-disclosure
  summary_line: security.txt
slug: astera-labs
tags:
- Company
- Semiconductors
- Hardware
- AI Infrastructure
- Data Center
- Connectivity
- PCIe
- CXL
- Ethernet
- Fleet Management
- Telemetry
- Device Management
website: https://www.asteralabs.com/
---
