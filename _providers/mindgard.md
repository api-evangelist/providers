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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/mindgard/security/mindgard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindgard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mindgard.ai
- group: other
  title: ''
  type: Platform
  url: https://mindgard.ai/platform
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mindgard.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mindgard.ai/api-reference/projects/list-projects
- group: docs
  title: ''
  type: CLIReference
  url: https://docs.mindgard.ai/user-guide/cli-reference
- group: build
  title: ''
  type: PythonSDK
  url: https://docs.mindgard.ai/user-guide/python-sdk
- group: build
  title: ''
  type: AttackLibrary
  url: https://docs.mindgard.ai/attack-library/jailbreaks/overview
- group: build
  title: ''
  type: RemediationLibrary
  url: https://docs.mindgard.ai/remediation-library/anonymization-of-data
- group: design
  title: ''
  type: WorkflowIntegrations
  url: https://docs.mindgard.ai/user-guide/workflow-integrations
- group: other
  title: ''
  type: EnterpriseSetup
  url: https://docs.mindgard.ai/user-guide/enterprise-setup
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Mindgard
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/mindgard/
- group: build
  title: ''
  type: BurpExtension
  url: https://github.com/Mindgard/mindgard-burp-extension
- group: build
  title: ''
  type: GitHubAction
  url: https://github.com/Mindgard/mindgard-github-action-example
- group: other
  title: ''
  type: Research
  url: https://mindgard.ai/blog
- group: other
  title: ''
  type: Customers
  url: https://mindgard.ai/customers
- group: auth
  title: ''
  type: Disclosures
  url: https://mindgard.ai/disclosures
- group: other
  title: ''
  type: Services
  url: https://mindgard.ai/services
- group: learn
  title: ''
  type: AIAcademy
  url: https://mindgard.ai/ai-academy
- group: company
  title: ''
  type: Careers
  url: https://mindgard.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://mindgard.ai/contact
- group: company
  title: ''
  type: About
  url: https://mindgard.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mindgard
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/mindgardai
- group: company
  title: ''
  type: Blog
  url: https://mindgard.ai/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mindgard/ai-ide-skills
created: '2026-05-25'
description: Mindgard is a UK-based offensive AI security company (London/Lancaster, spun out of Lancaster University) that provides an automated AI red-teaming and security testing platform for large language models, AI agents, and generative AI systems. Mindgard's platform combines AI Discovery and Recon (mapping the AI attack surface and shadow AI usage), continuous AI Red Teaming against evolving attacker techniques, AI Assessment, AI Runtime Protection, and Model Scanning, backed by a research-led attack library covering jailbreaks (ActorAttack, Crescendo, EvilConfidant, PersonGPT, DevModeV2, AsciiArtAttack, AntiGPT), prompt-injection techniques (Ascii85, AnsiEscaped, AnsiRaw and others), and policy/violation testing (MaliciousGeneration, PromptAlignment). Developers and security teams integrate Mindgard via a public REST API (projects, tests, multi-turn tests, datasets, findings, reconnaissance), a Python CLI (`pip install mindgard`), a Python SDK, a Burp Suite extension, and a GitHub
  Action for adding red-team checks to MLOps pipelines. The company also maintains and contributes to open-source security tooling including PyRIT integrations, an OpenAI-compatible LLM-Guard proxy, a chatbot API wrapper for testing web chatbots, and proof-of-concept vulnerability demonstrations (document RCE in LangChain agents, hidden audio jailbreaks, prompt-jailbreak demos). Mindgard's commercial model is enterprise SaaS with platform and services tiers; pricing is gated behind a sales conversation, and the platform is positioned for security, AppSec, and AI governance teams testing customer-facing or internally deployed AI systems.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mindgard.png
layout: provider
modified: '2026-05-25'
name: Mindgard
nav: Providers
network: true
overview: 'Mindgard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Security, AI Red Teaming, LLM Security, Generative AI Security, and Prompt Injection.


  Mindgard''s developer surface includes documentation, API reference, GitHub presence, engineering blog, and 23 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.39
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
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.4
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
screenshot: https://apis.io/screenshots/mindgard/mindgard-2026-06-20T185600.png
security:
- kind: domain-security
  name: Mindgard Domain Security
  slug: mindgard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mindgard
tags:
- AI Security
- AI Red Teaming
- LLM Security
- Generative AI Security
- Prompt Injection
- Jailbreak Testing
- AI Discovery
- AI Runtime Protection
- Model Scanning
- AI Governance
- Offensive Security
- MLOps
website: https://mindgard.ai
---
