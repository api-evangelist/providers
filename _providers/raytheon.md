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
  href: https://artifacts.apis.io/raytheon/hosts/raytheon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raytheon-hosts.yml
- group: other
  href: https://artifacts.apis.io/raytheon/vendors/raytheon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raytheon-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.rtx.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.rtx.com/raytheon/who-we-are/leadership
- group: auth
  href: https://artifacts.apis.io/raytheon/security/raytheon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raytheon-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/raytheon
- group: company
  title: ''
  type: Website
  url: https://www.rtx.com/raytheon
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rtx.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rtx.com/terms-of-use
- group: other
  title: ''
  type: ParentOrganization
  url: https://www.rtx.com
- group: other
  title: ''
  type: SoftwarePlatform
  url: https://www.rtx.com/raytheon/eagle/capabilities
- group: company
  title: ''
  type: Blog
  url: https://www.rtx.com/raytheon/rss-feeds/news
- group: commercial
  href: https://artifacts.apis.io/raytheon/terms/raytheon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/raytheon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/raytheon/privacy/raytheon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raytheon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/raytheon/eligibility/raytheon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/raytheon-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/raytheon/data-license/raytheon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/raytheon-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: Raytheon's site on www.rtx.com/raytheon serves only corporate pages (leadership, news, privacy, terms); api.rtx.com does not resolve, no contract, MCP or agent card answered on any RTX host, and the github.com/Raytheon org has zero public repos and no ownership evidence.
  evidence:
  - status: 200
    url: https://www.rtx.com/raytheon
  - status: 0
    url: https://api.rtx.com/openapi.json
  - status: 404
    url: https://www.rtx.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-04-28'
description: Raytheon is an American aerospace and defense manufacturer operating as a business of RTX Corporation, the world's largest aerospace and defense company. Raytheon designs, develops, and produces advanced defense systems including precision weapons, air and missile defense systems, sensors, radar, electronic warfare, command-and-control solutions, and cyber capabilities for the U.S. military and allied governments worldwide. Key products include the Patriot missile defense system, StormBreaker smart weapons, RAIVEN electro-optical/infrared sensor suites, and advanced electronic attack systems. Raytheon also develops world-class logistics software through the EAGLE team supporting production management, technical manual development, and product support data. No public developer API or machine-readable specification is available at this time; Raytheon's software solutions are deployed within government program contracts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/raytheon.png
layout: provider
modified: '2026-05-02'
name: Raytheon
nav: Providers
network: true
overview: 'Raytheon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aerospace, Command and Control, Cybersecurity, Defense, and Electronic Warfare.


  Raytheon''s developer surface includes engineering blog and 15 more developer resources.'
press:
- date: ''
  title: Raytheon Intelligence & Space and C3.ai Form Alliance to ...
  url: https://c3.ai/raytheon-intelligence-space-and-c3-ai-form-alliance-to-accelerate-military-ai-adoption/
- date: ''
  title: RTX's Raytheon announces strategic collaboration with ...
  url: https://www.rtx.com/news/news-center/2025/12/04/rtxs-raytheon-announces-strategic-collaboration-with-aws-to-improve-services-for
- date: ''
  title: Patriot One Secures $2.0M USD from Raytheon ...
  url: https://xtractone.com/corporate-news/patriot-one-secures-2-0m-usd-from-raytheon-technologies-corporation/
- date: ''
  title: IBM and Raytheon Technologies to Collaborate on Artificial ...
  url: https://newsroom.ibm.com/2021-10-11-IBM-and-Raytheon-Technologies-to-Collaborate-on-Artificial-Intelligence,-Cryptography-and-Quantum-Technologies
- date: ''
  title: RTX's Raytheon demonstrates first-ever AI/ML-powered ...
  url: https://www.rtx.com/news/news-center/2025/02/24/rtxs-raytheon-demonstrates-first-ever-ai-ml-powered-radar-warning-receiver-for-4
random_paper: 34
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 13.3
      score: 13.0
      weight: 0.15
    base: 11.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.56
  coverage:
    artifact_dirs: 14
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
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/raytheon/raytheon-2026-06-20T192618.png
security:
- kind: domain-security
  name: Raytheon Domain Security
  slug: raytheon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: raytheon
tags:
- Aerospace
- Command and Control
- Cybersecurity
- Defense
- Electronic Warfare
- Fortune 500
- Government
- Manufacturing
- Missile Defense
- Radar
- Sensors
website: https://www.rtx.com/raytheon
---
