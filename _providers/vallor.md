---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 26
common:
- group: company
  title: ''
  type: Website
  url: https://www.vallor.ai/
- group: company
  title: ''
  type: Blog
  url: https://vallor.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vallor.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vallor.ai/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BoardAI
- group: auth
  href: https://artifacts.apis.io/vallor/security/vallor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vallor-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.vallor.ai/trust
- group: auth
  href: https://artifacts.apis.io/vallor/security/vallor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vallor-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vallor/llms/vallor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vallor-llms.txt
- group: build
  href: https://artifacts.apis.io/vallor/packages/vallor-packages.yml
  title: ''
  type: Packages
  url: packages/vallor-packages.yml
- group: agent
  href: https://artifacts.apis.io/vallor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/vallor/terms/vallor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vallor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vallor/privacy/vallor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vallor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vallor/compliance/vallor-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vallor-compliance.yml
- group: other
  href: https://artifacts.apis.io/vallor/eligibility/vallor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vallor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vallor/ai-preferences/vallor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vallor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vallor/data-license/vallor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vallor-data-license.yml
created: '2026-07-17'
description: Vallor (Board AI, Inc.) is an AI coworker for procurement, legal, and sales teams that puts contracts on autopilot. Val reads every contract across the existing stack, drafts redlines against a playbook, flags risks, monitors obligations, renewals, SLAs, and rebates against live ERP and AP data, and answers plain-English questions with citations back to the source clause. It connects to 1,000+ systems including SAP, NetSuite, Snowflake, Salesforce, Ironclad, Icertis, DocuSign, and Slack, and ships a first-party Claude Code / Cowork plugin marketplace with 32 agent skills and 9 background agents for contract management and strategic sourcing. SOC 2 Type II audited and GDPR compliant, with customer data staying in the customer tenant. Backed by Bloomberg Beta.
image: https://utfs.io/f/4334ef13-0077-4cb2-9547-d3ee878612a5-umqjto.png
layout: provider
modified: '2026-07-21'
name: Vallor
nav: Providers
network: true
overview: 'Vallor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Contract Management, Contract Lifecycle Management, Procurement, and Legal.


  Vallor''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 17.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.68
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.7
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vallor/vallor-2026-09-02T165329.png
security:
- kind: domain-security
  name: Vallor Domain Security
  slug: vallor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vallor Trust Center
  slug: vallor-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 32
skills:
- name: 7-step-negotiation
  slug: vallor-7-step-negotiation
  url: https://artifacts.apis.io/vallor/skills/vallor-7-step-negotiation.md
- name: amendment-history
  slug: vallor-amendment-history
  url: https://artifacts.apis.io/vallor/skills/vallor-amendment-history.md
- name: category-strategy
  slug: vallor-category-strategy
  url: https://artifacts.apis.io/vallor/skills/vallor-category-strategy.md
- name: cold-start-interview
  slug: vallor-cold-start-interview
  url: https://artifacts.apis.io/vallor/skills/vallor-cold-start-interview.md
- name: contract-approval-deck
  slug: vallor-contract-approval-deck
  url: https://artifacts.apis.io/vallor/skills/vallor-contract-approval-deck.md
- name: contract-brief
  slug: vallor-contract-brief
  url: https://artifacts.apis.io/vallor/skills/vallor-contract-brief.md
- name: contract-dashboard
  slug: vallor-contract-dashboard
  url: https://artifacts.apis.io/vallor/skills/vallor-contract-dashboard.md
- name: contract-exec-summary
  slug: vallor-contract-exec-summary
  url: https://artifacts.apis.io/vallor/skills/vallor-contract-exec-summary.md
- name: contract-interactive-html
  slug: vallor-contract-interactive-html
  url: https://artifacts.apis.io/vallor/skills/vallor-contract-interactive-html.md
- name: contract-prep
  slug: vallor-contract-prep
  url: https://artifacts.apis.io/vallor/skills/vallor-contract-prep.md
- name: contract-redline-docx
  slug: vallor-contract-redline-docx
  url: https://artifacts.apis.io/vallor/skills/vallor-contract-redline-docx.md
- name: contract-redline
  slug: vallor-contract-redline
  url: https://artifacts.apis.io/vallor/skills/vallor-contract-redline.md
- name: contract-report-html
  slug: vallor-contract-report-html
  url: https://artifacts.apis.io/vallor/skills/vallor-contract-report-html.md
- name: customize
  slug: vallor-customize
  url: https://artifacts.apis.io/vallor/skills/vallor-customize.md
- name: design
  slug: vallor-design
  url: https://artifacts.apis.io/vallor/skills/vallor-design.md
- name: direct-materials-evaluation
  slug: vallor-direct-materials-evaluation
  url: https://artifacts.apis.io/vallor/skills/vallor-direct-materials-evaluation.md
- name: escalation-flagger
  slug: vallor-escalation-flagger
  url: https://artifacts.apis.io/vallor/skills/vallor-escalation-flagger.md
- name: matter-workspace
  slug: vallor-matter-workspace
  url: https://artifacts.apis.io/vallor/skills/vallor-matter-workspace.md
- name: nda-review
  slug: vallor-nda-review
  url: https://artifacts.apis.io/vallor/skills/vallor-nda-review.md
- name: negotiation-report
  slug: vallor-negotiation-report
  url: https://artifacts.apis.io/vallor/skills/vallor-negotiation-report.md
- name: renewal-tracker
  slug: vallor-renewal-tracker
  url: https://artifacts.apis.io/vallor/skills/vallor-renewal-tracker.md
- name: review-proposals
  slug: vallor-review-proposals
  url: https://artifacts.apis.io/vallor/skills/vallor-review-proposals.md
- name: review
  slug: vallor-review
  url: https://artifacts.apis.io/vallor/skills/vallor-review.md
- name: rfq-analysis
  slug: vallor-rfq-analysis
  url: https://artifacts.apis.io/vallor/skills/vallor-rfq-analysis.md
slug: vallor
tags:
- Company
- Contract Management
- Contract Lifecycle Management
- Procurement
- Legal
- Sales
- Artificial Intelligence
- AI Agents
website: https://www.vallor.ai/
---
