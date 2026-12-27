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
  href: https://artifacts.apis.io/zealth/hosts/zealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/zealth/vendors/zealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zealth-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zealth/security/zealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zealth-ai.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zealth-AI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zealth-ai/
coverage:
  checked: '2026-12-24'
  detail: zealth-ai.com (the site Y Combinator links for Zealth, W21) now renders as a single-page healthcare AI strategy consultancy offering advisory services through a contact form and a Calendly link, with no developer docs, llms.txt, sitemap or API host behind it.
  evidence:
  - status: 200
    url: https://www.zealth-ai.com/
  - status: 404
    url: https://www.zealth-ai.com/llms.txt
  - status: 404
    url: https://www.zealth-ai.com/sitemap.xml
  - status: 200
    url: https://github.com/Zealth-AI
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Zealth AI (zealth-ai.com) is a healthcare AI strategy and product leadership firm founded by Dr. Monika Mehta, offering venture building, AI and digital transformation strategy, and product and platform strategy to hospitals, pharma, insurers and HealthTech companies. It grew out of Zealth, a Y Combinator Winter 2021 company from Bengaluru that built remote monitoring software for cancer patients after hospital discharge; Y Combinator still links the Zealth listing to zealth-ai.com. The current site is a consulting front door with a contact form and booking link, and publishes no developer program, API documentation or machine-readable contract.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/65c71334-a989-46d6-b4a1-8f3e08717281/id-preview-7530863a--3a7fbc2a-803a-481b-b8cf-1bb2f008b91a.lovable.app-1773565095470.png
layout: provider
modified: '2026-12-24'
name: Zealth AI
nav: Providers
network: true
overview: Zealth AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Consulting, and Digital Health.
random_paper: 8
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zealth AI Domain Security
  slug: zealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zealth
tags:
- Company
- Healthcare
- Artificial Intelligence
- Consulting
- Digital Health
- Remote Patient Monitoring
website: https://zealth-ai.com/
---
