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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.classiq.io/blog
- group: auth
  href: https://artifacts.apis.io/classiq/security/classiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/classiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.classiq.io
- group: other
  title: ''
  type: Platform
  url: https://platform.classiq.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.classiq.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.classiq.io/getting-started
- group: docs
  title: ''
  type: SDKReference
  url: https://docs.classiq.io/sdk-reference
- group: docs
  title: ''
  type: QmodReference
  url: https://docs.classiq.io/qmod-reference
- group: docs
  title: ''
  type: UserGuide
  url: https://docs.classiq.io/user-guide
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.classiq.io/tutorials
- group: other
  title: ''
  type: Algorithms
  url: https://docs.classiq.io/algorithms
- group: other
  title: ''
  type: Applications
  url: https://docs.classiq.io/applications
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.classiq.io/release-notes
- group: build
  title: ''
  type: PythonSDK
  url: https://pypi.org/project/classiq/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Classiq
- group: build
  title: ''
  type: Library
  url: https://github.com/Classiq/classiq-library
- group: other
  title: ''
  type: Insights
  url: https://www.classiq.io/insights
- group: operate
  title: ''
  type: Slack
  url: https://classiq-community.slack.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/classiq
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Classiq_
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@classiqtech
- group: operate
  title: ''
  type: Contact
  url: https://www.classiq.io/contact
created: '2026-05-25'
description: Classiq Technologies is a Tel Aviv, Israel headquartered enterprise quantum software company founded in 2020 by Nir Minerbi (CEO), Amir Naveh (CPO), and Dr. Yehuda Naveh (CTO), positioning itself as a high-level quantum algorithm design platform that lets organizations build, scale, and deploy quantum algorithms across any hardware or simulator without writing low-level gate code. Its flagship offering centers on Qmod, an intuitive quantum modeling language, and a hardware-aware synthesis engine that compiles functional quantum models into optimized circuits with constraint-driven optimization, transpilation, and execution session management across cloud quantum providers including AWS Braket, Azure Quantum, GCP, IBM Quantum, IonQ, OQC, Alice and Bob, and C12. The platform is delivered through the Classiq Studio web IDE at platform.classiq.io, a public Python SDK (`pip install classiq`) currently at version 1.14.0 covering synthesis, execution, analysis, and application libraries
  for chemistry (QSP), finance (IQAE), and quantum machine learning (QSVM, QML), plus an AI-assisted natural language interface for algorithm design. Classiq publishes the largest open quantum algorithm library on GitHub at github.com/Classiq/classiq-library (2,000+ stars, Jupyter Notebook, MIT license) with reference implementations across optimization, linear solvers, quantum machine learning, chemistry, finance, logistics, cybersecurity, and physical systems. Customers include Microsoft, AWS, NVIDIA, HSBC, Citibank, BMW, and Rolls-Royce; the company is SOC 2 and GDPR compliant. Classiq has raised over $200M including a $110M Series C in May 2025 with backers such as AMD Ventures, Qualcomm Ventures, IonQ, Bank Leumi, Mirae Asset Capital, and SoftBank. Classiq's developer surface is the Python SDK and Qmod language — there is no public REST API or OpenAPI specification; the Mintlify-hosted `docs.classiq.io/api-reference/openapi.json` endpoint currently returns the default Mintlify Plant
  Store placeholder rather than a real API contract.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/classiq.png
layout: provider
modified: '2026-10-06'
name: Classiq
nav: Providers
network: true
overview: 'Classiq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Quantum Computing, Quantum Software, Quantum Algorithm Design, Quantum Programming Language, and Qmod.


  Classiq''s developer surface includes engineering blog, documentation, getting-started guide, release notes, GitHub presence, YouTube channel, and 16 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 12.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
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
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/classiq/classiq-2026-06-20T174445.png
security:
- kind: domain-security
  name: Classiq Domain Security
  slug: classiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: classiq
tags:
- Quantum Computing
- Quantum Software
- Quantum Algorithm Design
- Quantum Programming Language
- Qmod
- Quantum Synthesis
- Quantum Circuits
- Hardware Agnostic
- Quantum Machine Learning
- Quantum Chemistry
- Quantum Finance
- Quantum Optimization
- Enterprise Quantum
- Python SDK
- AI Assisted Development
website: https://www.classiq.io
---
