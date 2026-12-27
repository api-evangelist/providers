---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://perit.ai/trust
- group: auth
  title: ''
  type: Security
  url: https://perit.ai/trust
- group: auth
  href: https://artifacts.apis.io/peritai/security/peritai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/peritai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/peritai/llms/peritai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peritai-llms.txt
- group: other
  href: https://artifacts.apis.io/peritai/hosts/peritai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peritai-hosts.yml
- group: other
  href: https://artifacts.apis.io/peritai/vendors/peritai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peritai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://perit.ai/
- group: auth
  href: https://artifacts.apis.io/peritai/security/peritai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/peritai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/peritai/security/peritai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peritai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://perit.ai/blogs/
- group: commercial
  title: ''
  type: Pricing
  url: https://perit.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://perit.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perit.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perit.ai/privacy
- group: operate
  title: ''
  type: FAQ
  url: https://perit.ai/faq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/perit-ai
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/perit-ai
- group: other
  title: ''
  type: DataResidency
  url: https://perit.ai/data-residency
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://perit.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: Perit AI sells training-data collection, annotation and dataset licensing by quote; its own llms.txt index, sitemap and pricing page list no API, developer docs or SDK, and the only machine endpoint seen (workspace.perit.ai/api/mcp, 401) is an undocumented contributor-workspace route.
  evidence:
  - status: 200
    url: https://perit.ai/llms.txt
  - status: 200
    url: https://perit.ai/sitemap.xml
  - status: 200
    url: https://perit.ai/pricing
  - status: 401
    url: https://workspace.perit.ai/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Perit AI (the Perit brand of Zyno AI Inc, backed by Y Combinator) is a training-data company that collects and annotates speech, video, image and text for AI labs, voice-agent teams and robotics teams. It runs custom data collection and annotation programs, licenses datasets through a data marketplace, captures physical-AI data (egocentric video, depth, teleoperation, hand pose, tactile), builds speech-to-speech RL environments and publishes speech-to-text and word-alignment benchmarks. It publishes no public developer API; engagements are quoted per program and open datasets are distributed on Hugging Face.
image: https://perit.ai/og-image.png
layout: provider
modified: '2026-12-23'
name: Perit AI
nav: Providers
network: true
overview: 'Perit AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Training Data, Data Annotation, and Speech.


  Perit AI''s developer surface includes engineering blog, pricing, support, FAQ, and 15 more developer resources.'
plans:
- name: Perit AI Plans Pricing
  plan_count: 0
  slug: peritai-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 15.1
      score: 30.5
      weight: 0.15
    base: 15.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perit AI Domain Security
  slug: peritai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Perit AI Vulnerability Disclosure
  slug: peritai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Perit AI Trust Center
  slug: peritai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: peritai
tags:
- Company
- Artificial Intelligence
- Training Data
- Data Annotation
- Speech
- Datasets
- Robotics
- Benchmarks
website: https://perit.ai/
---
