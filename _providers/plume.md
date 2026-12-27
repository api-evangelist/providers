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
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.plume.com/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://www.plume.com/newsroom.rss
- group: auth
  href: https://artifacts.apis.io/plume/security/plume-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plume-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/plume/security/plume-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plume-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plume.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.opensync.io/developer
- group: docs
  title: ''
  type: Documentation
  url: https://opensync.atlassian.net/wiki/spaces/OCC/overview
- group: start
  title: ''
  type: Sandbox
  url: https://www.opensync.io/get-started#the-opensync-sandbox
- group: operate
  title: ''
  type: Support
  url: https://support.plume.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plume-design
- group: auth
  title: ''
  type: Compliance
  url: https://www.plume.com/trust
- group: auth
  href: https://artifacts.apis.io/plume/security/plume-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plume-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://vdp.plume.com
- group: design
  href: https://artifacts.apis.io/plume/lifecycle/plume-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plume-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status-gamma-prod.plumenet.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plume.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plume.com/legal/privacy
- group: other
  href: https://artifacts.apis.io/plume/compliance/plume-compliance.yml
  title: ''
  type: Attestations
  url: compliance/plume-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/plume/terms/plume-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plume-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plume/privacy/plume-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plume-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plume/eligibility/plume-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plume-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/plume/data-license/plume-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plume-data-license.yml
created: '2026-07-17'
description: Plume Design, Inc. is a SaaS platform for internet service providers, delivering managed WiFi, network intelligence, and cyber-security services to ISP subscribers at global scale. Its product suite includes Haystack (network intelligence and observability), Plume Home (residential WiFi and cyber protection), WorkPass (small-business connectivity), Uprise (multi-dwelling-unit WiFi management), and Sweepr (AI-orchestrated ISP customer support). Plume is the primary sponsor of OpenSync, an open-source software-defined-networking framework for CPE and consumer networking devices that exposes northbound cloud APIs. Backed by SoftBank Vision Fund.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plume.png
layout: provider
modified: '2026-10-06'
name: Plume
nav: Providers
network: true
overview: 'Plume is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Wi-Fi, ISP, and Smart Home.


  Plume''s developer surface includes engineering blog, documentation, sandbox, support, and 18 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 24.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.13
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 26.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plume/plume-2026-09-02T151532.png
security:
- kind: domain-security
  name: Plume Domain Security
  slug: plume-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Plume Vulnerability Disclosure
  slug: plume-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Plume Trust Center
  slug: plume-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27701:2019, Data Privacy Framework, GDPR
slug: plume
tags:
- Company
- Enterprise
- Wi-Fi
- ISP
- Smart Home
- Network Intelligence
- Cybersecurity
- Software-as-a-Service
- Open Sync
- CPE
- Connectivity
website: https://www.plume.com/
---
