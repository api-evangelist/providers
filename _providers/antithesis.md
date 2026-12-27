---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
  score: 7.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to the Antithesis autonomous testing platform via tenant-scoped webhook endpoints. POST /basic_test launches a test run; POST /debugging starts a multiverse debugging session. Auth
  name: Antithesis Platform API (Webhooks)
  slug: antithesis-platform-api-webhooks
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://antithesis.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://antithesis.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://antithesis.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://antithesis.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://antithesis.com/docs/reference/rest_api/
- group: start
  title: ''
  type: GettingStarted
  url: https://antithesis.com/docs/getting_started/setup_guide/
- group: company
  title: ''
  type: Blog
  url: https://antithesis.com/learn/?category=Blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/antithesishq
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/antithesis
- group: start
  title: ''
  type: Login
  url: https://antithesis.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://antithesis.com/legal/terms_of_use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://antithesis.com/legal/privacy_policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.antithesis.com/
- group: auth
  href: https://artifacts.apis.io/antithesis/authentication/antithesis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/antithesis-authentication.yml
- group: build
  href: https://artifacts.apis.io/antithesis/packages/antithesis-packages.yml
  title: ''
  type: Packages
  url: packages/antithesis-packages.yml
- group: build
  href: https://artifacts.apis.io/antithesis/packages/antithesis-packages.yml
  title: ''
  type: SDKs
  url: packages/antithesis-packages.yml
- group: build
  href: https://artifacts.apis.io/antithesis/cli/antithesis-cli.yml
  title: ''
  type: CLI
  url: cli/antithesis-cli.yml
- group: agent
  href: https://artifacts.apis.io/antithesis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/antithesis/llms/antithesis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/antithesis-llms.txt
- group: design
  href: https://artifacts.apis.io/antithesis/conventions/antithesis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/antithesis-conventions.yml
- group: design
  href: https://artifacts.apis.io/antithesis/conformance/antithesis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/antithesis-conformance.yml
- group: auth
  href: https://artifacts.apis.io/antithesis/security/antithesis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antithesis-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/antithesis/terms/antithesis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/antithesis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/antithesis/privacy/antithesis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/antithesis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/antithesis/compliance/antithesis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/antithesis-compliance.yml
- group: other
  href: https://artifacts.apis.io/antithesis/eligibility/antithesis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/antithesis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/antithesis/ai-preferences/antithesis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/antithesis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/antithesis/data-license/antithesis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/antithesis-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/antithesishq/antithesis-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/antithesishq/antithesis-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/antithesishq/aardvark-arena
created: '2026-07-17'
description: Antithesis is an autonomous software testing platform that finds deep bugs in mission-critical systems using deterministic simulation and continuous fuzzing. It runs your entire system inside a deterministic hypervisor, injects faults and network partitions, explores reachable states, and reproduces any bug perfectly for time-travel "multiverse" debugging and automated root-cause analysis. Teams integrate through language SDKs (Go, Java, C/C++, Python, JavaScript, Rust, .NET) that define always/sometimes properties and assertions, package their software with Docker Compose or Kubernetes, then launch tests through a webhook/REST API or the snouty CLI. It is used to harden databases, distributed systems, blockchains, and financial trading infrastructure.
image: https://github.com/antithesishq.png
layout: provider
modified: '2026-10-06'
name: Antithesis
nav: Providers
network: true
overview: 'Antithesis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Testing, Software Testing, and Deterministic Simulation.


  Antithesis'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, CLI, and 24 more developer resources.'
random_paper: 4
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 35.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.61
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 79.1
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 37.6
  provenance:
    conformance: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/antithesis/antithesis-2026-07-25T200432.png
security:
- kind: authentication
  name: Antithesis Authentication
  slug: antithesis-authentication
  summary_line: http/openIdConnect · 4 schemes
- kind: domain-security
  name: Antithesis Domain Security
  slug: antithesis-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: antithesis
tags:
- Company
- Developer Tools
- Testing
- Software Testing
- Deterministic Simulation
- Fuzzing
- Reliability
- Distributed Systems
- SDK
website: https://antithesis.com
---
