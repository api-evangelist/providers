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
    agent_skills: documented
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.4
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/fxlabs/security/fxlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fxlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apisec.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.apisec.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apisec.ai
- group: docs
  title: ''
  type: APIReference
  url: https://apisec-inc.github.io/documentation/
- group: other
  title: ''
  type: Platform
  url: https://apisec.ai/platform
- group: commercial
  title: ''
  type: Pricing
  url: https://apisec.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://apisec.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://apisec.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://cloud.apisecapps.com
- group: operate
  title: ''
  type: Support
  url: https://apisec.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apisec.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apisec-inc
- group: learn
  title: ''
  type: LearningHub
  url: https://apisecuniversity.com
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/EQcRw73NF2
- group: other
  title: ''
  type: Research
  url: https://labs.apisec.ai
- group: agent
  href: https://artifacts.apis.io/fxlabs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fxlabs/llms/fxlabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fxlabs-llms.txt
created: '2026-07-17'
description: APIsec (listed as "Fxlabs" in Canaan Partners' portfolio directory, which resolves to apisec.ai) is an AI-powered API and application security platform that delivers continuous, automated security testing across the full API lifecycle. Rather than only flagging potential issues, APIsec combines threat modeling, attack-surface mapping, and AI-driven exploit validation to prove which vulnerabilities are actually exploitable at runtime — producing replayable evidence and remediation guidance. Its products span the APIsec Platform (continuous scanning and OWASP API Top 10 coverage), apisec Surface (open-source mapping of APIs, endpoints, and AI connections), and a large practitioner community through APIsec University (150,000+ practitioners) and Discord (15,000+ members). The company also publishes open-source security tooling and Agent Skills that embed OWASP API Security Top 10 intelligence directly into AI coding agents such as Cursor, Claude Code, and Copilot.
image: https://raw.githubusercontent.com/apisec-inc/apisec-skills/main/logo.png
layout: provider
modified: '2026-07-19'
name: APIsec
nav: Providers
network: true
overview: 'APIsec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Security, Application Security, AppSec, and DevSecOps.


  APIsec''s developer surface includes documentation, API reference, pricing, engineering blog, signup flow, support, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 15.1
      score: 3.6
      weight: 0.15
    base: 17.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.1
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 18.1
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fxlabs/fxlabs-2026-07-25T215350.png
security:
- kind: domain-security
  name: APIsec Domain Security
  slug: fxlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: api-security-review
  slug: fxlabs-api-security-review
- name: auth-rbac-scaffold
  slug: fxlabs-auth-rbac-scaffold
- name: bola-detector
  slug: fxlabs-bola-detector
- name: injection-checker
  slug: fxlabs-injection-checker
- name: openapi-hardener
  slug: fxlabs-openapi-hardener
- name: security-test-generator
  slug: fxlabs-security-test-generator
slug: fxlabs
tags:
- Company
- API Security
- Application Security
- AppSec
- DevSecOps
- Vulnerability Testing
- OWASP
- Cybersecurity
- Artificial Intelligence
- Agent Skills
website: https://apisec.ai
---
