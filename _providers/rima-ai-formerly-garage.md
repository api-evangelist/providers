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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/rima-ai-formerly-garage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.getrima.ai/security
- group: auth
  href: https://artifacts.apis.io/rima-ai-formerly-garage/security/rima-ai-formerly-garage-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rima-ai-formerly-garage-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/rima-ai-formerly-garage/conformance/rima-ai-formerly-garage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rima-ai-formerly-garage-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rima-ai-formerly-garage/llms/rima-ai-formerly-garage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rima-ai-formerly-garage-llms.txt
- group: other
  href: https://artifacts.apis.io/rima-ai-formerly-garage/hosts/rima-ai-formerly-garage-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rima-ai-formerly-garage-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rima-ai-formerly-garage/security/rima-ai-formerly-garage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rima-ai-formerly-garage-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rima-ai-formerly-garage/security/rima-ai-formerly-garage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rima-ai-formerly-garage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rima-ai-formerly-garage/security/rima-ai-formerly-garage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rima-ai-formerly-garage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getrima.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.getrima.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://www.getrima.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.getrima.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getrima.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getrima.ai/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.getrima.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.getrima.ai/security
- group: other
  title: ''
  type: DataResidency
  url: https://www.getrima.ai/privacy
created: '2026-12-23'
description: 'Rima AI (formerly Garage; legal entity Garage Mobility, Inc., backed by Y Combinator) builds AI agents for regulated industries that prepare recurring, high-stakes document workflows with source provenance and human sign-off. Its first product, Rima, is AI-assisted tax resolution case preparation: it prepares IRS Forms 433-F, 433-A, 433-A (OIC) and 433-B, 1040 returns and Schedule C-format profit and loss statements from client documents, links every figure to its source page, flags gaps for review, and offers cited Internal Revenue Manual research through Advisor. Rima publishes no public API; it does publish an llms.txt and a free downloadable Claude skill for Form 433-F preparation.'
image: https://www.getrima.ai/og-services.jpg
layout: provider
modified: '2026-12-23'
name: Rima AI
nav: Providers
network: true
overview: 'Rima AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Tax Resolution, Artificial Intelligence, Document Automation, and Finance.


  Rima AI''s developer surface includes documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Rima AI Plans Pricing
  plan_count: 0
  slug: rima-ai-formerly-garage-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Rima AI Rate Limits
  slug: rima-ai-formerly-garage-rate-limits
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.0
      facet: regulatory
      mean: 12.1
      score: 32.1
      weight: 0.15
    base: 20.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rima AI Domain Security
  slug: rima-ai-formerly-garage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rima AI Vulnerability Disclosure
  slug: rima-ai-formerly-garage-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Rima AI Trust Center
  slug: rima-ai-formerly-garage-trust-center
  summary_line: CASA
skill_count: 1
skills:
- name: rima-433f
  slug: rima-ai-formerly-garage-rima-433f
  url: https://artifacts.apis.io/rima-ai-formerly-garage/skills/rima-ai-formerly-garage-rima-433f.md
slug: rima-ai-formerly-garage
tags:
- Accounting
- Tax Resolution
- Artificial Intelligence
- Document Automation
- Finance
- Regulated Industries
- Legal
- Healthcare
website: https://www.getrima.ai
---
