---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.infinera.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.nokia.com/optical-networks/ — a different registrable domain (infinera.com -> nokia.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Website
  url: https://www.infinera.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/infinera
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/infinera
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infinera
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infinera.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infinera.com/legal/
- group: build
  href: https://artifacts.apis.io/infinera/packages/infinera-packages.yml
  title: ''
  type: Packages
  url: packages/infinera-packages.yml
- group: build
  href: https://artifacts.apis.io/infinera/packages/infinera-packages.yml
  title: ''
  type: SDKs
  url: packages/infinera-packages.yml
- group: design
  href: https://artifacts.apis.io/infinera/conformance/infinera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infinera-conformance.yml
- group: auth
  href: https://artifacts.apis.io/infinera/security/infinera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinera-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/infinera/llms/infinera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinera-llms.txt
- group: commercial
  href: https://artifacts.apis.io/infinera/terms/infinera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/infinera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/infinera/privacy/infinera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infinera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/infinera/eligibility/infinera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/infinera-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/infinera/data-license/infinera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/infinera-data-license.yml
created: '2026-07-17'
description: Infinera is a vertically integrated optical networking and DWDM transport equipment vendor, known for its in-house photonic integrated circuits, coherent optical engines (ICE), XR optics, and the GX, Groove, and FlexILS system lines used by carriers, cloud/internet-content providers, and enterprises to build high-capacity transport networks. Infinera was acquired by Nokia (completed in 2025) and now operates as part of Nokia Optical Networks. Network programmability is delivered through open transport-networking standards (ONF TAPI, OpenConfig, gNMI/gNXI, NETCONF/YANG) and infrastructure automation (a published Terraform provider and an Ansible collection) rather than a single proprietary REST API.
image: https://avatars.githubusercontent.com/u/39196400?v=4
layout: provider
modified: '2026-07-19'
name: Infinera
nav: Providers
network: true
overview: 'Infinera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Optical Networking, Telecommunications, and Networking.


  Infinera''s developer surface includes documentation and 14 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 20.4
      score: 12.2
      weight: 0.15
    base: 19.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.2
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 18.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infinera/infinera-2026-07-25T222357.png
security:
- kind: domain-security
  name: Infinera Domain Security
  slug: infinera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: infinera
tags:
- Company
- Hardware
- Optical Networking
- Telecommunications
- Networking
- DWDM
- Transport Network
- Network Automation
website: https://www.infinera.com
---
