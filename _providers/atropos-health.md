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
- group: auth
  href: https://artifacts.apis.io/atropos-health/security/atropos-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atropos-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atroposhealth.com
- group: other
  title: ''
  type: Technology
  url: https://www.atroposhealth.com/technology/
- group: other
  title: ''
  type: GenevaOS
  url: https://www.atroposhealth.com/geneva-os/
- group: other
  title: ''
  type: ChatRWD
  url: https://www.atroposhealth.com/chatrwd/
- group: other
  title: ''
  type: EvidenceAgent
  url: https://www.atroposhealth.com/atropos-evidence-agent/
- group: other
  title: ''
  type: Alexandria
  url: https://www.atroposhealth.com/alexandria/
- group: other
  title: ''
  type: Solutions
  url: https://www.atroposhealth.com/solutions/
- group: other
  title: ''
  type: HealthSystems
  url: https://www.atroposhealth.com/health-systems/
- group: other
  title: ''
  type: LifeSciences
  url: https://www.atroposhealth.com/life-sciences/
- group: company
  title: ''
  type: About
  url: https://www.atroposhealth.com/about-us/
- group: other
  title: ''
  type: Resources
  url: https://www.atroposhealth.com/resources/
- group: company
  title: ''
  type: Blog
  url: https://www.atroposhealth.com/blog/
- group: company
  title: ''
  type: News
  url: https://www.atroposhealth.com/news-media/
- group: operate
  title: ''
  type: PressRelease
  url: https://www.atroposhealth.com/press-release/
- group: company
  title: ''
  type: Careers
  url: https://www.atroposhealth.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.atroposhealth.com/contact-us/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/atroposhealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atropos-health
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AtroposHealth
created: '2026-05-24'
description: Atropos Health is a Stanford-spinout, New York / Bay Area real-world evidence (RWE) company founded in 2020 by Nigam Shah, Brigham Hyde, and Saurabh Gombar to close the medical "evidence gap" by converting routine healthcare data into publication-grade observational studies in minutes instead of months. Its flagship platform GENEVA OS (Generative Evidence Acceleration Operating System) is a federated, cloud-agnostic operating system that installs behind the customer's firewall, ingests longitudinal patient records as in-memory patient-timeline objects, and exposes a Temporal Query Language (TQL) and Advanced Cohort Engine (ACE) for rapid observational analyses without moving PHI. On top of GENEVA OS, Atropos offers ChatRWD, a conversational chat-to-database application that generates full observational studies from natural-language clinical questions, the Atropos Evidence Agent (an agentic AI deployed at Stanford Health Care and developed in collaboration with Microsoft to surface
  RWE directly inside clinical workflows and notes), Green Button (the original on-demand consult-style evidence service that gave rise to the company), Forge (study automation), and Alexandria, marketed as the world's largest body of precision evidence-based findings with 33M+ entries used for clinical decision support and LLM training. The company sells into health systems (pharmacy, research informatics, value-based care, GME) and life sciences (brand planning, HEOR, medical affairs, R&D, commercial analytics, precision-medicine AI/ML), is backed by Valtruis, Emerson Collective, Breyer Capital, McKinsey Ventures, Cencora Ventures, Presidio Ventures, Merck Global Health Innovation, Samsung Next, and others, and partners with Stanford Health Care, Mayo Clinic Platform, and Microsoft. Atropos has no public developer API, SDK, or open-source release; GENEVA OS, TQL, ACE, ChatRWD, and the Evidence Agent are proprietary enterprise software delivered under contract to health-system and life-sciences
  customers, and the company's public GitHub org contains only forks (FAISS, HELM, security-policy-templates, terraform-aws-github-runner) and a small number of internal research notebooks rather than any shippable client library.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atropos-health.png
layout: provider
modified: '2026-05-24'
name: Atropos Health
nav: Providers
network: true
overview: 'Atropos Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real-World Evidence, Real-World Data, Clinical Evidence, Observational Studies, and Healthcare Analytics.


  Atropos Health''s developer surface includes engineering blog, product news, GitHub presence, and 17 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 6.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.39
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atropos-health/atropos-health-2026-06-20T172538.png
security:
- kind: domain-security
  name: Atropos Health Domain Security
  slug: atropos-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atropos-health
tags:
- Real-World Evidence
- Real-World Data
- Clinical Evidence
- Observational Studies
- Healthcare Analytics
- Health Data
- Generative AI
- AI Agents
- Clinical Decision Support
- Life Sciences
- Health Systems
- Pharma
- HEOR
- Federated Analytics
- Temporal Query Language
- Patient Timelines
- GENEVA OS
- ChatRWD
- Alexandria
- Green Button
- Stanford Spinout
website: https://www.atroposhealth.com
---
