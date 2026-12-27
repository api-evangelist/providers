---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/heeler/plans/heeler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heeler-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/heeler/security/heeler-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/heeler-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/heeler/security/heeler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heeler-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heeler.com
- group: commercial
  title: ''
  type: Pricing
  url: https://heeler.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://heeler.com/get-a-demo
- group: start
  title: ''
  type: Login
  url: https://app.heeler.com/
- group: company
  title: ''
  type: Blog
  url: https://heeler.com/resource-center
- group: operate
  title: ''
  type: Support
  url: https://heeler.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heeler.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heeler.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.heeler.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heeler-security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.heeler.com
- group: build
  href: https://artifacts.apis.io/heeler/cli/heeler-cli.yml
  title: ''
  type: CLI
  url: cli/heeler-cli.yml
- group: build
  href: https://artifacts.apis.io/heeler/packages/heeler-packages.yml
  title: ''
  type: Packages
  url: packages/heeler-packages.yml
- group: agent
  href: https://artifacts.apis.io/heeler/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heeler/conformance/heeler-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heeler-conformance.yml
- group: design
  href: https://artifacts.apis.io/heeler/lifecycle/heeler-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/heeler-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/heeler/llms/heeler-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heeler-llms.txt
- group: commercial
  href: https://artifacts.apis.io/heeler/terms/heeler-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heeler-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heeler/privacy/heeler-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heeler-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heeler/compliance/heeler-compliance.yml
  title: ''
  type: Attestations
  url: compliance/heeler-compliance.yml
- group: other
  href: https://artifacts.apis.io/heeler/eligibility/heeler-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heeler-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/heeler/ai-preferences/heeler-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/heeler-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/heeler/data-license/heeler-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/heeler-data-license.yml
created: '2026-07-17'
description: Heeler is the Agentic Development Security Platform — machine-speed security for AI-written code. As coding agents (Claude Code, Cursor, GitHub Copilot) and AI attackers reshape the software development lifecycle, Heeler prevents vulnerabilities during code generation, autonomously fixes dependency and code issues with CI-validated merge-ready pull requests, and continuously audits open source (SCA), code security (SAST), secrets, and agent-skill threats across the AI SDLC. It embeds security policy into coding agents through MCP servers and agent skills, deploys without build modification ("live in a day"), and is SOC 2 Type II certified. Heeler is backed by Norwest Venture Partners.
image: https://cdn.prod.website-files.com/66cf69c0cc1c2187f845d6c7/6a3c61fb045913ca45e87790_og_B2_revised.png
layout: provider
modified: '2026-07-19'
name: Heeler
nav: Providers
network: true
overview: 'Heeler is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Application Security, DevSecOps, and Artificial Intelligence.


  Heeler''s developer surface includes pricing, signup flow, engineering blog, support, CLI, and 21 more developer resources.'
plans:
- name: Heeler Plans Pricing
  plan_count: 6
  slug: heeler-plans-pricing
random_paper: 29
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 33.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.1
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 34.1
  provenance:
    conformance: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heeler/heeler-2026-07-25T220905.png
security:
- kind: domain-security
  name: Heeler Domain Security
  slug: heeler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Heeler Trust Center
  slug: heeler-trust-center
  summary_line: SOC 2 Type II
skill_count: 8
skills:
- name: heeler-license-check
  slug: heeler-license-check
  url: https://artifacts.apis.io/heeler/skills/heeler-license-check.md
- name: heeler-malicious-package-scan
  slug: heeler-malicious-package-scan
  url: https://artifacts.apis.io/heeler/skills/heeler-malicious-package-scan.md
- name: heeler-recommended-version
  slug: heeler-recommended-version
  url: https://artifacts.apis.io/heeler/skills/heeler-recommended-version.md
- name: heeler-scan-all
  slug: heeler-scan-all
  url: https://artifacts.apis.io/heeler/skills/heeler-scan-all.md
- name: heeler-secrets-scan
  slug: heeler-secrets-scan
  url: https://artifacts.apis.io/heeler/skills/heeler-secrets-scan.md
- name: heeler-security-review
  slug: heeler-security-review
  url: https://artifacts.apis.io/heeler/skills/heeler-security-review.md
- name: heeler-threat-modeling
  slug: heeler-threat-modeling
  url: https://artifacts.apis.io/heeler/skills/heeler-threat-modeling.md
- name: heeler-vulnerabilities-scan
  slug: heeler-vulnerabilities-scan
  url: https://artifacts.apis.io/heeler/skills/heeler-vulnerabilities-scan.md
slug: heeler
tags:
- Company
- Security
- Application Security
- DevSecOps
- Artificial Intelligence
- Agents
- MCP
- Agent Skills
- Code Security
- Vulnerability Management
- SAST
- Software Composition Analysis
- Secrets Detection
- AI SDLC
website: https://heeler.com
---
