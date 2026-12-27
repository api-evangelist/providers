---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Landbase cloud gateway that landbase-cli calls in platform mode. It backs natural-language audience search and agent runs, dataset upload/lineage/download, record match, synchronous person/company
  name: Landbase Platform API
  slug: landbase-platform-api
artifact_total: 31
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.landbase.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.landbase.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.landbase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.landbase.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.landbase.com/docs/reference/search
- group: start
  title: ''
  type: GettingStarted
  url: https://www.landbase.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.landbase.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.landbase.com/landbase/directories
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/landbaseapp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.landbase.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://accounts.landbase.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://accounts.landbase.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.landbase.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.landbase.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/landbase/security/landbase-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/landbase-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/landbase/llms/landbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/landbase-llms.txt
- group: agent
  href: https://artifacts.apis.io/landbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/landbase/cli/landbase-cli.yml
  title: ''
  type: CLI
  url: cli/landbase-cli.yml
- group: build
  href: https://artifacts.apis.io/landbase/packages/landbase-packages.yml
  title: ''
  type: Packages
  url: packages/landbase-packages.yml
- group: operate
  href: https://artifacts.apis.io/landbase/changelog/landbase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/landbase-changelog.yml
- group: design
  href: https://artifacts.apis.io/landbase/lifecycle/landbase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/landbase-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/landbase/authentication/landbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/landbase-authentication.yml
- group: design
  href: https://artifacts.apis.io/landbase/conventions/landbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/landbase-conventions.yml
- group: design
  href: https://artifacts.apis.io/landbase/conventions/landbase-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/landbase-conventions.yml
- group: design
  href: https://artifacts.apis.io/landbase/errors/landbase-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/landbase-error-codes.yml
- group: design
  href: https://artifacts.apis.io/landbase/conformance/landbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/landbase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/landbase/well-known/landbase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/landbase-well-known.yml
- group: auth
  href: https://artifacts.apis.io/landbase/security/landbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landbase-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/landbase/plans/landbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/landbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/landbase/rate-limits/landbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/landbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/landbase/terms/landbase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/landbase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/landbase/privacy/landbase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/landbase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/landbase/compliance/landbase-compliance.yml
  title: ''
  type: Attestations
  url: compliance/landbase-compliance.yml
- group: other
  href: https://artifacts.apis.io/landbase/eligibility/landbase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/landbase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/landbase/ai-preferences/landbase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/landbase-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/landbase/data-license/landbase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/landbase-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/landbaseapp/landbase-agent-plugins
created: '2026-08-23'
description: 'Landbase is a Palo Alto, California go-to-market (GTM) data and agentic-AI company whose platform builds, qualifies, enriches and activates B2B audiences from natural-language requests. Its GTM-1/GTM-2 Omni models sit behind a B2B database of 300M+ contacts with 1,500+ enrichment fields, an agentic search surface, lookalike expansion, AI lead qualification, and email/LinkedIn outbound campaign execution. Landbase''s programmable surface is deliberately agent-first rather than REST-first: the documented client is `landbase-cli`, a self-updating binary distributed from cli.landbase.com that talks to the cloud gateway at api.landbase.com, returns JSON on stdout and stable error codes on stderr, and ships a library of provider-authored Agent Skills for Claude Code and Codex. No OpenAPI description of the gateway is published; the gateway itself sits behind a Cloudflare bot challenge on every path except /.well-known/.'
finops:
- has_sources: true
  method: derived
  name: Landbase Finops
  primary_unit: credits
  service_category: ''
  slug: landbase-finops
  template: false
image: https://cdn.prod.website-files.com/663db35157fcd223250841ff/665df6511f919f2ee06412ee_webclip-landbase.png
layout: provider
modified: '2026-10-06'
name: Landbase
nav: Providers
network: true
overview: 'Landbase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Go-To-Market, Sales, Marketing, and B2B Data.


  Landbase''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Landbase Plans Pricing
  plan_count: 5
  slug: landbase-plans-pricing
- name: Landbase Price Estimates
  plan_count: 0
  slug: landbase-price-estimates
random_paper: 26
rate_limits:
- limit_count: 4
  name: Landbase Rate Limits
  slug: landbase-rate-limits
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 46.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.8
  coverage:
    artifact_dirs: 29
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 47.8
  provenance:
    conformance: first-party
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/landbase/landbase-2026-09-02T150332.png
security:
- kind: authentication
  name: Landbase Authentication
  slug: landbase-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Landbase Domain Security
  slug: landbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Landbase Trust Center
  slug: landbase-trust-center
  summary_line: trust center published
skill_count: 23
skills:
- name: contact-enrich
  slug: contact-enrich
- name: contacts-import
  slug: contacts-import
- name: dataset-management
  slug: dataset-management
- name: dataset-pipeline
  slug: dataset-pipeline
- name: dedupe-leads
  slug: dedupe-leads
- name: icp-capture
  slug: icp-capture
- name: landbase-email-campaigns
  slug: landbase-email-campaigns
- name: landbase-feedback
  slug: landbase-feedback
- name: landbase-linkedin-campaigns
  slug: landbase-linkedin-campaigns
- name: landbase-quickstart
  slug: landbase-quickstart
- name: landbase-search
  slug: landbase-search
- name: list-similarity-check
  slug: list-similarity-check
- name: lookalike-expansion
  slug: lookalike-expansion
- name: match-lookup
  slug: match-lookup
- name: presentation
  slug: presentation
- name: prospect-builder
  slug: prospect-builder
- name: qualify-leads
  slug: qualify-leads
- name: query-assist
  slug: query-assist
- name: tam-mapping
  slug: tam-mapping
- name: transcript-synthesis
  slug: transcript-synthesis
- name: workflow-enrich
  slug: workflow-enrich
- name: workflow-monitor
  slug: workflow-monitor
- name: workflow-transform
  slug: workflow-transform
slug: landbase
tags:
- Company
- Go-To-Market
- Sales
- Marketing
- B2B Data
- Data Enrichment
- Artificial Intelligence
- Agents
- Command Line Interface
- Lead Generation
website: https://www.landbase.com/
---
