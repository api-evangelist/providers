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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Unified API gateway for NTT Communications / NTT DOCOMO BUSINESS enterprise services. Catalogs APIs across Network, Cloud, Voice, App, Management, and Core categories — including Arcstar Universal One
  name: NTT DOCOMO BUSINESS Developer Portal
  slug: ntt-communications-developer-portal
- description: NTT Communications' Enterprise Cloud 2.0 control APIs for provisioning compute, storage, networking, and managed services. Programmatic access is provided via the eclsdk Python SDK, eclcloud Go SDK, t
  name: Smart Data Platform — Enterprise Cloud 2.0
  slug: smart-data-platform-cloud
- description: Network control APIs for NTT Communications' Flexible InterConnect service, enabling programmatic management of inter-cloud and inter-DC connectivity. Exposed through the terraform-provider-fic Terraf
  name: Smart Data Platform — Flexible InterConnect
  slug: smart-data-platform-network
- description: IoT device-management platform exposing a documented OpenAPI specification for device, measurement, alarm, event, and tenant management. Targets industrial and enterprise IoT deployments.
  name: NTT Communications Things Cloud
  slug: things-cloud
- description: 'Family of APIs for NTT Communications'' Arcstar Universal One managed VPN/network service — including traffic and contract info, circuit alarm retrieval, Flexible-Ethernet bandwidth and route control, '
  name: Arcstar Universal One APIs
  slug: arcstar-universal-one
- description: NTT DOCOMO's developer portal for smartphone-application APIs, launched November 2013. Provides API keys, console, and developer account management for DOCOMO services targeted at mobile-app builders.
  name: docomo Developer Support
  slug: docomo-developer-support
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/ntt-com/security/ntt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ntt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://group.ntt/en/
- group: company
  title: ''
  type: Website
  url: https://www.global.ntt/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ntt.com/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.smt.docomo.ne.jp/
- group: other
  title: ''
  type: SmartDataPlatform
  url: https://sdpf.ntt.com/
- group: other
  title: ''
  type: NTTDocomo
  url: https://www.docomo.ne.jp/english/
- group: other
  title: ''
  type: NTTCommunications
  url: https://www.ntt.com/en.html
- group: other
  title: ''
  type: NTTDATA
  url: https://www.nttdata.com/global/en/
- group: other
  title: ''
  type: NTTLtd
  url: https://services.global.ntt/
- group: other
  title: ''
  type: NTTResearch
  url: https://ntt-research.com/
- group: other
  title: ''
  type: IOWN
  url: https://group.ntt/en/newsrelease/iown/
- group: build
  title: NTT DOCOMO BUSINESS (nttcom)
  type: GitHubOrganization
  url: https://github.com/nttcom
- group: build
  title: NTT DATA
  type: GitHubOrganization
  url: https://github.com/NTTDATA
- group: build
  title: NTT DATA EMEA
  type: GitHubOrganization
  url: https://github.com/NTTDATA-EMEA
- group: build
  title: NTT DATA DACH
  type: GitHubOrganization
  url: https://github.com/NTTDATA-DACH
- group: build
  title: NTT DATA Innovation & Technology
  type: GitHubOrganization
  url: https://github.com/NTTDATAInnovation
- group: build
  title: Launch by NTT DATA
  type: GitHubOrganization
  url: https://github.com/launchbynttdata
- group: build
  title: NTT DATA OSS Professional Team
  type: GitHubOrganization
  url: https://github.com/nttdata-oss
- group: operate
  title: ''
  type: PressReleases
  url: https://group.ntt/en/newsrelease/
- group: company
  title: ''
  type: Careers
  url: https://group.ntt/en/careers/
- group: other
  title: ''
  type: Sustainability
  url: https://group.ntt/en/csr/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ntt/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/NTTGlobal
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nttcom/moq-wasm
created: '2026-05-25'
description: NTT (Nippon Telegraph and Telephone Corporation) is a Tokyo-headquartered global technology and telecommunications group with roughly 340,000 employees and a 150-year history of innovation. The group operates through five business divisions — Consulting & IT Services, Mobile Solutions, Smart Tech, Consumer & Business, and Research & Development — and is anchored by major subsidiaries including NTT DOCOMO (Japan's largest mobile carrier), NTT Communications / NTT DOCOMO BUSINESS (enterprise cloud, network, and platform services), NTT DATA Group (global IT services and systems integration), NTT Ltd. (managed services), and NTT Research. NTT exposes a substantial developer surface through the NTT DOCOMO BUSINESS Developer Portal at developer.ntt.com, which catalogs enterprise APIs across Network (Arcstar Universal One, Flexible InterConnect, Global M2M), Cloud (Smart Data Platform, Enterprise Cloud 2.0), Voice, App (Safety Confirmation, Text & Language Analysis, Speech Recognition),
  Management (asset visibility, vulnerability), and Core (Authorization, Billing, API Log, Business Process, Service Order, Pay-per-use, Price, Organization, Personal Profile) categories. The group also publishes IoT APIs (Things Cloud) and a docomo Developer support portal at dev.smt.docomo.ne.jp. NTT's primary open source presence is the nttcom GitHub organization, which ships the Enterprise Cloud Python and Go SDKs (eclsdk / eclcloud), the eclcli command-line tool, Terraform providers for Enterprise Cloud 2.0 (terraform-provider- ecl) and Flexible InterConnect (terraform-provider-fic), the ksot network-IaC framework, the pola stateful PCE / PCEP library, the fluvia eBPF/XDP IPFIX exporter, and threatconnectome for SBOM-driven vulnerability management. NTT DATA additionally maintains regional GitHub orgs (NTTDATA, NTTDATA-EMEA, NTTDATA-DACH, NTTDATAInnovation, launchbynttdata, nttdata-oss) covering testing automation, Kubernetes plugins, and LLM observability tooling. NTT also drives the
  IOWN (Innovative Optical and Wireless Network) initiative, photonics and optical-quantum research, and responsible AI development across its R&D arm.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ntt-com.png
layout: provider
modified: '2026-05-25'
name: NTT
nav: Providers
network: true
overview: 'NTT is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Communications Things Cloud, and 5 more. Tagged areas include Telecommunications, Mobile Network, Enterprise Cloud, Smart Data Platform, and IOWN.


  NTT''s developer surface includes YouTube channel and 24 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.91
      facet: regulatory
      mean: 20.4
      score: 1.0
      weight: 0.15
    base: 22.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.53
  coverage:
    artifact_dirs: 6
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 19.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ntt-com/ntt-com-2026-06-20T190459.png
security:
- kind: domain-security
  name: NTT Domain Security
  slug: ntt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ntt-com
tags:
- Telecommunications
- Mobile Network
- Enterprise Cloud
- Smart Data Platform
- IOWN
- 5G
- IoT
- Things Cloud
- Network APIs
- SD-WAN
- Photonics
- Japan
- Systems Integration
website: https://group.ntt/en/
---
