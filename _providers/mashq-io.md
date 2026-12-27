---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Mashq Agentic Access
  operation_count: 4
  slug: mashq-io-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, JSON-RPC 2.0) with read-only tools list_exams, get_exam and get_practice_questions. No sign-in is needed.
  name: Mashq MCP Server
  slug: mashq-mcp-server
- baseURL: https://mashq.io
  baseurl_source: declared
  description: The Agents API from Mashq, for agents.
  name: Mashq Agents API
  slug: mashq-io-agents-api
- baseURL: https://mashq.io
  baseurl_source: declared
  description: The Mcp API from Mashq, for mcp.
  name: Mashq MCP API
  slug: mashq-io-mcp-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/mashq-io/agentic-access/mashq-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mashq-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mashq-io/rate-limits/mashq-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mashq-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mashq-io/plans/mashq-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mashq-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mashq-io/rules/mashq-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mashq-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/mashq-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mashq-io/conventions/mashq-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mashq-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mashq-io/security/mashq-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mashq-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/mashq-io/errors/mashq-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mashq-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mashq-io/conformance/mashq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mashq-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mashq-io/llms/mashq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mashq-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mashq-io/mcp/mashq-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mashq-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/mashq-io/well-known/mashq-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mashq-io-security.txt
- group: agent
  href: https://artifacts.apis.io/mashq-io/well-known/mashq-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mashq-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mashq-io/hosts/mashq-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mashq-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mashq-io/vendors/mashq-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mashq-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://mashq.io/
- group: auth
  href: https://artifacts.apis.io/mashq-io/security/mashq-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mashq-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mashq-io/security/mashq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mashq-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://mashq.io/ai-agents
- group: start
  title: ''
  type: SignUp
  url: https://mashq.io/app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mashq.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mashq.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://mashq.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://mashq.io/faq
- group: company
  title: ''
  type: About
  url: https://mashq.io/about
- group: company
  title: ''
  type: Partners
  url: https://mashq.io/partners
- group: commercial
  title: ''
  type: Pricing
  url: https://mashq.io/#pricing
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/mashq_official/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/profile.php?id=61596623732095
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mashq.io/privacy
created: '2026-12-25'
description: Mashq is a free MCQ practice and timed mock-test site, run by Helisys, for students preparing for entrance, licensing, civil service, citizenship and driving theory exams worldwide (MDCAT, NEET, SAT, MCAT, PLAB 1, IELTS Reading and more). It publishes a free, read-only, keyless agent API and a remote MCP server so AI assistants and apps can list exams, read each exam's format, subjects and topics, and fetch practice questions with answers and explanations.
image: https://mashq.io/assets/og.jpg?v=d56ac22e
layout: provider
mcp_servers:
- description: Remote MCP server (Streamable HTTP, JSON-RPC 2.0) giving AI assistants free, read-only access to Mashq's exam list, exam details and practice questions with answers and explanations. No sign-in is nee
  name: Mashq MCP Server
  slug: mashq-mcp-server
modified: '2026-12-25'
name: Mashq
nav: Providers
network: true
overview: 'Mashq publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Agents API, MCP API, and 1 more. Tagged areas include Company, Education, Exam Preparation, Test Prep, and MCP.


  The Mashq catalog on APIs.io includes 1 Spectral governance ruleset.


  Mashq''s developer surface includes documentation, signup flow, support, FAQ, pricing, and 25 more developer resources.'
plans:
- name: Mashq Plans Pricing
  plan_count: 1
  slug: mashq-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Mashq Rate Limits
  slug: mashq-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Mashq API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: mashq-io-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 18.4
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.14
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 15.7
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Mashq Domain Security
  slug: mashq-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mashq Vulnerability Disclosure
  slug: mashq-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: quiz-a-learner
  slug: mashq-io-quiz-a-learner
  url: https://artifacts.apis.io/mashq-io/skills/mashq-io-quiz-a-learner.md
- name: targeted-topic-practice
  slug: mashq-io-targeted-topic-practice
  url: https://artifacts.apis.io/mashq-io/skills/mashq-io-targeted-topic-practice.md
slug: mashq-io
tags:
- Company
- Education
- Exam Preparation
- Test Prep
- MCP
- AI Agents
- Practice Questions
website: https://mashq.io/
---
