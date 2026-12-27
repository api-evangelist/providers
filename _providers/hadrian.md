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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/hadrian/json-ld/hadrian-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hadrian-context.jsonld
- group: design
  href: https://artifacts.apis.io/hadrian/vocabulary/hadrian-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hadrian-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hadrian/llms/hadrian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hadrian-llms.txt
- group: agent
  href: https://artifacts.apis.io/hadrian/well-known/hadrian-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hadrian-well-known.yml
- group: other
  href: https://artifacts.apis.io/hadrian/hosts/hadrian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hadrian-hosts.yml
- group: build
  href: https://artifacts.apis.io/hadrian/integrations/hadrian-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hadrian-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hadrian/vendors/hadrian-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hadrian-vendors.yml
- group: build
  href: https://artifacts.apis.io/hadrian/packages/hadrian-packages.yml
  title: ''
  type: SDKs
  url: packages/hadrian-packages.yml
- group: build
  href: https://artifacts.apis.io/hadrian/packages/hadrian-packages.yml
  title: ''
  type: Packages
  url: packages/hadrian-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atlas.hadrian.co/terms-of-service.pdf
- group: company
  title: ''
  type: Blog
  url: https://www.hadrian.co/blog/atlas
- group: auth
  href: https://artifacts.apis.io/hadrian/security/hadrian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hadrian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hadrian.co
- group: company
  title: ''
  type: About
  url: https://www.hadrian.co/about
- group: company
  title: ''
  type: Press
  url: https://www.hadrian.co/press
- group: company
  title: ''
  type: Careers
  url: https://www.hadrian.co/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.hadrian.co/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hadrian.co/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hadrianautomation
- group: other
  href: https://artifacts.apis.io/hadrian/privacy/hadrian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hadrian-privacy-policy.yml
coverage:
  checked: '2026-12-09'
  detail: No public developer documentation or machine-readable API contracts were found after probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.hadrian.co/openapi.json
  reason: no-developer-program
  state: none
created: '2026-05-24'
description: 'Hadrian (Hadrian Automation) is a Los Angeles-area precision-manufacturing company founded in 2020 by Chris Power, building software-driven, AI-powered factories that produce high-tolerance machined components for the aerospace and defense industrial base — including parts for rockets, satellites, jets, drones, and missiles. The company''s core software stack is Opus, described as a full-stack, AI-powered Factory Autonomy platform that interprets legacy engineering designs, automates CNC machining, inspection, tool-path optimization, adaptive programming, scheduling, and quality assurance, and enables new operators to be productive in 30 days or less. Hadrian operates multiple factories — Factory 2 (F2) and Factory X (FX) in Torrance, California, and Factory 3 (F3) in Mesa, Arizona — and offers three commercial models: precision component manufacturing, Manufacturing-as-a-Service (dedicated automation cells for a single customer), and Factories-as-a-Service (turnkey factory
  design and operation). Customers and partners include major aerospace and defense primes such as Lockheed Martin. Hadrian has also launched an additive manufacturing division to expand U.S. defense production capacity. The Opus platform is internal-only — Hadrian sells finished precision parts and factory capacity, not software access — and there is no public developer API, SDK, GitHub organization, or open-source release for Opus or any Hadrian system.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hadrian.png
jsonld:
- class_count: 26
  name: Hadrian Context
  property_count: 14
  slug: hadrian-context
layout: provider
modified: '2026-05-24'
name: Hadrian
nav: Providers
network: true
overview: 'Hadrian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Precision Manufacturing, Autonomous Manufacturing, Factory Autonomy, and CNC Machining.


  The Hadrian catalog on APIs.io includes 1 JSON-LD context.


  Hadrian''s developer surface includes engineering blog and 19 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 17.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.71
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 18.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hadrian/hadrian-2026-06-20T182510.png
security:
- kind: domain-security
  name: Hadrian Domain Security
  slug: hadrian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hadrian
tags:
- Manufacturing
- Precision Manufacturing
- Autonomous Manufacturing
- Factory Autonomy
- CNC Machining
- Aerospace
- Defense
- Industrial Automation
- Robotics
- AI Factory
- Opus Platform
- 3D Printing
- Hardware
website: https://www.hadrian.co
---
