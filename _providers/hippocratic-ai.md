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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 13
common:
- group: company
  title: ''
  type: Blog
  url: https://hippocraticai.com/press/
- group: auth
  href: https://artifacts.apis.io/hippocratic-ai/security/hippocratic-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hippocratic-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hippocratic-ai/security/hippocratic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hippocratic-ai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://hippocraticai.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.hippocraticai.com/
- group: start
  title: ''
  type: Login
  url: https://safetyportal.hippocraticai.com/signin
- group: start
  title: ''
  type: SafetyPortal
  url: https://safetyportal.hippocraticai.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.hippocraticai.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.hippocraticai.com/careers
- group: company
  title: ''
  type: Newsroom
  url: https://www.hippocraticai.com/news
- group: other
  title: ''
  type: Research
  url: https://www.hippocraticai.com/research
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hippocratic-ai-health
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hippocraticai
- group: other
  title: ''
  type: Customers
  url: ''
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: other
  title: ''
  type: Funding
  url: ''
- group: agent
  title: ''
  type: LlmsText
  url: https://hippocraticai.com/llms.txt
created: '2026-05-23'
description: Hippocratic AI builds safety-focused generative AI agents for non-diagnostic healthcare tasks, powered by its Polaris constellation architecture. Polaris 5.0 is a multi-trillion-parameter constellation of specialized models clinically validated by U.S.-licensed clinicians. Hippocratic AI sells agents such as Nurse Co-Pilot and AI Front Door to health systems, payors, and life-sciences organizations through enterprise sales rather than a self-service public API.
features:
- description: Multi-trillion-parameter constellation of specialized healthcare models with a large core model and supporting expert models for tasks such as medication, labs, EHR interaction, and empathy.
  name: Polaris Constellation Architecture
- description: Latest generation, a ~5T-parameter constellation built around a 700B-parameter core, reported to outperform major frontier models on clinical accuracy, safety, regulatory compliance, and empathy.
  name: Polaris 5.0
- description: Voice agent for inbound patient phone calls, scheduling, intake, and triage handoff.
  name: AI Front Door
- description: AI nurse agent that supports patient-facing nursing workflows, with launch partners including Cincinnati Children's.
  name: Nurse Co-Pilot
- description: Library of specialized agents across provider, payor, and pharma sectors.
  name: 1000+ Healthcare Agents
- description: Agents validated by more than 7,500 U.S.-licensed clinicians across more than 725,000 test calls.
  name: Clinical Validation
- description: Hippocratic AI explicitly excludes diagnosis, prescription, hospice care, mental health disorders, and pediatric care under age two from agent scope.
  name: Safety Guardrails
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hippocratic-ai.png
layout: provider
modified: '2026-10-06'
name: Hippocratic AI
nav: Providers
network: true
overview: 'Hippocratic AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Generative AI, Healthcare Agents, Clinical AI, and Patient Engagement.


  Hippocratic AI''s developer surface includes engineering blog, authentication, and 12 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 12.1
      score: 17.9
      weight: 0.15
    base: 13.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hippocratic-ai/hippocratic-ai-2026-06-20T182751.png
security:
- kind: domain-security
  name: Hippocratic AI Domain Security
  slug: hippocratic-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Hippocratic AI Vulnerability Disclosure
  slug: hippocratic-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hippocratic-ai
tags:
- Healthcare
- Generative AI
- Healthcare Agents
- Clinical AI
- Patient Engagement
- Voice AI
- Safety
- HIPAA
use_cases:
- description: AI Front Door handles inbound patient phone interactions for health systems.
  name: Inbound Patient Calls
- description: Outbound chronic-care management, post-discharge follow-up, and adherence calls.
  name: Care Management
- description: Donor and patient outreach (for example Gift of Life Marrow Registry, with more than 550,000 volunteer donors).
  name: Patient Engagement at Scale
- description: Agentic AI for biopharma and medtech workflows under a global collaboration with BCG.
  name: Biopharma and Medtech
website: https://www.hippocraticai.com/
---
