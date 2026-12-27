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
    agent_skills: partial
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
    markdown_negotiation: true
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
  score: 2.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/ericsson/security/ericsson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ericsson-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ericsson.com/en
- group: other
  title: ''
  type: NetworkAPIs
  url: https://www.ericsson.com/en/enterprise/network-apis
- group: other
  title: ''
  type: Aduna
  url: https://adunaglobal.com/
- group: company
  title: ''
  type: AdunaNewsroom
  url: https://adunaglobal.com/newsroom/
- group: other
  title: ''
  type: Vonage
  url: https://developer.vonage.com/en/home
- group: other
  title: ''
  type: EnterpriseWireless
  url: https://www.cradlepoint.com/
- group: other
  title: ''
  type: IntelligentAutomationPlatform
  url: https://www.ericsson.com/en/cloud-software-and-services/intelligent-automation-platform
- group: other
  title: ''
  type: CAMARA
  url: https://camaraproject.org/
- group: company
  title: ''
  type: About
  url: https://www.ericsson.com/en/about-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.ericsson.com/en/news
- group: company
  title: ''
  type: Blog
  url: https://www.ericsson.com/en/blog
- group: company
  title: ''
  type: ResearchBlog
  url: https://www.ericsson.com/en/blog/research
- group: company
  title: ''
  type: Investors
  url: https://www.ericsson.com/en/investors
- group: company
  title: ''
  type: Careers
  url: https://www.ericsson.com/en/careers
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Ericsson
- group: build
  title: ''
  type: GitHubResearch
  url: https://github.com/EricssonResearch
- group: build
  title: ''
  type: GitHubIAP
  url: https://github.com/ericsson-iap
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ericsson
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ericsson
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ericsson
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ericssonresearch/agent-directory
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ericssonresearch/academic-writing-review
created: '2026-05-25'
description: 'Ericsson (Telefonaktiebolaget LM Ericsson) is a Swedish multinational networking and telecommunications equipment vendor headquartered in Kista, Stockholm. Founded in 1876, the company supplies mobile and fixed network infrastructure to communication service providers worldwide and operates across three product areas: Networks (5G RAN, 5G Core, Cloud RAN, transport), Cloud Software & Services (OSS/BSS, orchestration, billing, charging, analytics), and Enterprise Wireless Solutions (private 5G via Cradlepoint). Ericsson holds more than 60,000 granted patents and operates 21 R&D centers, with networks that carry roughly 40 percent of the world''s mobile data traffic. In 2024 Ericsson and twelve major operators — AT&T, Bharti Airtel, Deutsche Telekom, KDDI, Orange, Reliance Jio, Singtel, Telefonica, Telstra, T-Mobile, Verizon, and Vodafone — closed Aduna, a 50:50 joint venture that aggregates CAMARA-aligned network APIs (SIM Swap, Number Verification, Quality on Demand, Device
  Location, Device Reachability, Scam Signal, Call Forwarding Signal, Connectivity Insights, OTP SMS) and exposes them through hyperscaler and CPaaS channel partners (Microsoft Azure Marketplace, Google Cloud, Vonage, Sinch, Infobip). Ericsson also owns Vonage (acquired 2022), which operates the public-facing developer portal for many of these network capabilities, and runs the Ericsson Intelligent Automation Platform (EIAP) for ORAN-aligned rApp development. Ericsson does not publish a single consolidated developer portal or canonical OpenAPI catalog at ericsson.com — its programmable surface is delivered indirectly through Aduna, Vonage, and channel partners, and most of its public GitHub presence is research tooling and infrastructure software (CodeChecker, CodeCompass, ecchronos) rather than developer-facing APIs.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ericsson.png
layout: provider
modified: '2026-05-25'
name: Ericsson
nav: Providers
network: true
overview: 'Ericsson is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Networks, 5G, 5G RAN, and 5G Core.


  Ericsson''s developer surface includes engineering blog, GitHub presence, YouTube channel, and 20 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 20.4
      score: 2.9
      weight: 0.15
    base: 7.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.72
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ericsson/ericsson-2026-06-20T180812.png
security:
- kind: domain-security
  name: Ericsson Domain Security
  slug: ericsson-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ericsson
tags:
- Telecommunications
- Networks
- 5G
- 5G RAN
- 5G Core
- Cloud RAN
- ORAN
- Network APIs
- CAMARA
- Aduna
- Programmable Networks
- Network Exposure
- Telecom Equipment
- Enterprise Wireless
- Private 5G
- OSS BSS
- Vonage
- Cradlepoint
- Sweden
website: https://www.ericsson.com/en
---
