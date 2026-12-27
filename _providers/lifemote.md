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
- group: company
  title: ''
  type: Website
  url: https://lifemote.com
- group: company
  title: ''
  type: Blog
  url: https://www.lifemote.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.lifemote.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lifemote
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/6756bcab7372a4eb7f4795cd/69a7fae1557368961c2a4834_lifemote.com-privacy-policy.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lifemote-networks
- group: company
  title: ''
  type: Twitter
  url: https://x.com/lifemote
- group: agent
  href: https://artifacts.apis.io/lifemote/llms/lifemote-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lifemote-llms.txt
- group: auth
  href: https://artifacts.apis.io/lifemote/security/lifemote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifemote-domain-security.yml
created: '2026-07-17'
description: Lifemote Networks is an Istanbul-based provider of AI-driven home Wi-Fi analytics and experience management for broadband ISPs and network operators. A software agent running on the subscriber gateway or access point streams detailed in-home Wi-Fi performance telemetry to Lifemote's cloud, which scores quality of experience per household and per device and isolates root causes such as poor coverage, misplaced repeaters, congested or co-channel Wi-Fi, legacy client devices, and non-Wi-Fi interference. Operators consume the results through a web application for first-line support, proactive maintenance, churn detection and mesh/gateway upselling, plus quarterly expert-reviewed QoE reports. Lifemote markets a full-featured API for integrating this data with in-house OSS/BSS systems and support workflows, but that API is sold and provisioned through direct enterprise engagement — there is no public developer portal, documentation site, machine-readable specification, or self-service
  sign-up. Customers named publicly include A1, Community Fibre, Online.nl, and Tusass.
image: https://cdn.prod.website-files.com/6756bcab7372a4eb7f4795cd/67b303d505dc2f9dbcabb1ca_Group%202379.png
layout: provider
modified: '2026-07-19'
name: Lifemote
nav: Providers
network: true
overview: 'Lifemote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networking, Wi-Fi, Broadband, and Telecommunications.


  Lifemote''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.48
      facet: regulatory
      mean: 20.4
      score: 3.9
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lifemote/lifemote-2026-07-25T225039.png
security:
- kind: domain-security
  name: Lifemote Domain Security
  slug: lifemote-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lifemote
tags:
- Company
- Networking
- Wi-Fi
- Broadband
- Telecommunications
- Analytics
- Artificial Intelligence
- Customer Experience
- Network Observability
- Internet Service Providers
website: https://lifemote.com
---
