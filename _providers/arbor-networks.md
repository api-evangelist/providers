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
api_count: 2
apis:
- description: 'JSON:API-compliant REST API for NETSCOUT Arbor Sightline (formerly SP/Peakflow), fully discoverable from the root URL /api/sp/. Exposes network traffic data, DDoS alerts, managed objects, mitigations '
  name: Arbor Sightline SP REST API
  slug: arbor-sightline-sp-rest-api
- description: REST API for NETSCOUT Arbor Edge Defense Manager (EDM) covering device management, alert and threat viewing (DDoS alerts, threats), traffic analysis, Contextual Threat Intelligence (CTI) data/config a
  name: Arbor Edge Defense Manager (EDM) API
  slug: arbor-edge-defense-manager-edm-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.netscout.com/rss.xml
- group: other
  title: NETSCOUT
  type: ParentCompany
  url: https://apis.io/providers/netscout/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/arbor/edm-api-docs/issues
- group: auth
  href: https://artifacts.apis.io/arbor-networks/security/arbor-networks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/arbor-networks-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.netscout.com/
- group: auth
  href: https://artifacts.apis.io/arbor-networks/security/arbor-networks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arbor-networks-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.netscout.com/data-privacy-and-trust-center
- group: auth
  href: https://artifacts.apis.io/arbor-networks/well-known/arbor-networks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arbor-networks-security.txt
- group: company
  title: ''
  type: Website
  url: https://www.netscout.com/arbor
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.netscout.com/arbor
- group: docs
  title: ''
  type: Documentation
  url: https://arbor.github.io/sp-rest-api-cookbook/
- group: docs
  title: ''
  type: APIReference
  url: https://arbor.github.io/sp-rest-api-cookbook/sp-rest-api-tutorial.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arbor
- group: build
  href: https://artifacts.apis.io/arbor-networks/packages/arbor-networks-packages.yml
  title: ''
  type: Packages
  url: packages/arbor-networks-packages.yml
- group: build
  href: https://artifacts.apis.io/arbor-networks/packages/arbor-networks-packages.yml
  title: ''
  type: SDKs
  url: packages/arbor-networks-packages.yml
- group: design
  href: https://artifacts.apis.io/arbor-networks/conformance/arbor-networks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arbor-networks-conformance.yml
- group: auth
  href: https://artifacts.apis.io/arbor-networks/security/arbor-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arbor-networks-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arbor-networks/well-known/arbor-networks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arbor-networks-well-known.yml
- group: other
  href: https://artifacts.apis.io/arbor-networks/compliance/arbor-networks-compliance.yml
  title: ''
  type: Attestations
  url: compliance/arbor-networks-compliance.yml
created: '2026-07-17'
description: Arbor Networks is the DDoS protection and network-visibility division of NETSCOUT (Arbor Networks was acquired by NETSCOUT in 2015). Drawing on more than 25 years of experience and visibility into roughly 800 Tbps of global internet traffic across 550+ service-provider and enterprise customers, Arbor builds products that detect and mitigate distributed denial-of-service (DDoS) attacks and provide network traffic analytics. Its portfolio includes Arbor Sightline (formerly Peakflow SP) for service-provider-scale monitoring, analytics and mitigation orchestration; Arbor Edge Defense (AED) as an inline stateless perimeter appliance; the Arbor Threat Mitigation System (TMS); Arbor Cloud managed scrubbing (16 global scrubbing centers, 15+ Tbps); and Arbor Spectrum/Insight for advanced threat analytics. Arbor exposes programmatic control primarily through the Sightline "SP REST API" (a JSON:API-compliant interface rooted at /api/sp/ on the appliance) and the Edge Defense Manager (EDM)
  API, with first-party client tooling published on GitHub and PyPI.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arbor-networks.png
layout: provider
modified: '2026-10-06'
name: Arbor Networks
nav: Providers
network: true
overview: 'Arbor Networks is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DDoS Protection, Network Security, Cybersecurity, and Threat Mitigation.


  Arbor Networks'' developer surface includes documentation, API reference, and 17 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 21.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 22.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arbor-networks/arbor-networks-2026-07-25T201002.png
security:
- kind: domain-security
  name: Arbor Networks Domain Security
  slug: arbor-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Arbor Networks Vulnerability Disclosure
  slug: arbor-networks-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Arbor Networks Trust Center
  slug: arbor-networks-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, PCI DSS, GDPR
slug: arbor-networks
tags:
- Company
- DDoS Protection
- Network Security
- Cybersecurity
- Threat Mitigation
- Network Visibility
- DDoS
- Security
website: https://www.netscout.com/arbor
---
