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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://movingatoms.ai/security/
- group: auth
  href: https://artifacts.apis.io/moving-atoms/security/moving-atoms-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/moving-atoms-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/moving-atoms/llms/moving-atoms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moving-atoms-llms.txt
- group: other
  href: https://artifacts.apis.io/moving-atoms/hosts/moving-atoms-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/moving-atoms-hosts.yml
- group: other
  href: https://artifacts.apis.io/moving-atoms/vendors/moving-atoms-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/moving-atoms-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://movingatoms.ai/press/
- group: start
  title: ''
  type: Login
  url: https://movingatoms.ai/app/sign-in
- group: auth
  href: https://artifacts.apis.io/moving-atoms/security/moving-atoms-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moving-atoms-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moving-atoms/security/moving-atoms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moving-atoms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/moving-atoms/security/moving-atoms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moving-atoms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://movingatoms.ai/
- group: company
  title: ''
  type: Blog
  url: https://movingatoms.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://movingatoms.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://movingatoms.ai/privacy/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://movingatoms.ai/
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Moving Atoms provides AI-driven solutions that convert point cloud data into Building Information Models (BIM) for architects, engineers, and construction firms. Their platform automates the scan-to-BIM workflow, delivering accurate Revit models within hours, accelerating project timelines and reducing manual effort. Backed by Y Combinator, the company focuses on integrating advanced computer vision and cloud processing to streamline the digital twin creation process for the AEC industry.
image: https://movingatoms.ai/home/media/og.jpg
layout: provider
modified: '2026-12-22'
name: Moving Atoms
nav: Providers
network: true
overview: 'Moving Atoms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, BIM, Construction, and Point Cloud.


  Moving Atoms'' developer surface includes engineering blog and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 15.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moving Atoms Domain Security
  slug: moving-atoms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Moving Atoms Vulnerability Disclosure
  slug: moving-atoms-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Moving Atoms Trust Center
  slug: moving-atoms-trust-center
  summary_line: SOC 2, ISO 27001
slug: moving-atoms
tags:
- Company
- Artificial Intelligence
- BIM
- Construction
- Point Cloud
website: https://movingatoms.ai/
---
