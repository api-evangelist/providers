---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 4.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ATSPrep provides resume checking, job matching, and resume building tools via its MCP endpoint.
  name: ATSPrep API
  slug: atsprep-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/atsprep-com/plans/atsprep-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atsprep-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/atsprep-com/changelog/atsprep-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/atsprep-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/atsprep-com/llms/atsprep-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atsprep-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/atsprep-com/mcp/atsprep-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atsprep-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/atsprep-com/hosts/atsprep-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atsprep-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/atsprep-com/vendors/atsprep-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atsprep-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://atsprep.com/ats-resume-template/registered-nurse
- group: operate
  title: ''
  type: ChangeLog
  url: https://atsprep.com/changelog
- group: auth
  href: https://artifacts.apis.io/atsprep-com/security/atsprep-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atsprep-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atsprep.com/
- group: company
  title: ''
  type: Blog
  url: https://atsprep.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://atsprep.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atsprep.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atsprep.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://atsprep.com/contact
- group: commercial
  href: https://artifacts.apis.io/atsprep-com/terms/atsprep-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atsprep-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atsprep-com/privacy/atsprep-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atsprep-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atsprep-com/eligibility/atsprep-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atsprep-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atsprep-com/ai-preferences/atsprep-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atsprep-com-ai-preferences.yml
created: '2026-11-02'
description: ATSPrep is a free, evidence‑first resume builder and job tracker that lets users tailor resumes with verifiable achievements, save multiple versions, track applications, and check PDF text recovery before submission. The web‑based tool runs locally in the browser, requires no account for core features, and offers optional paid Pro plans for AI‑enhanced editing and additional templates. It supports importing resumes from PDF, DOCX, TXT, or Markdown, provides a job‑fit matcher, and ensures privacy by never uploading personal data.
image: https://atsprep.com/icons/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at atsprep.com.
  name: ATSPrep MCP Server
  slug: atsprep-com-mcp-yml
modified: '2026-11-02'
name: ATSPrep
nav: Providers
network: true
overview: 'ATSPrep is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Resume Builder, Job-Tracker, Careers, and Applicant Tracking.


  ATSPrep''s developer surface includes changelog, signup flow, engineering blog, pricing, support, and 14 more developer resources.'
plans:
- name: ATSPrep Plans Pricing
  plan_count: 3
  slug: atsprep-com-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 23.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atsprep-com/atsprep-com-2026-12-08T193213.png
security:
- kind: domain-security
  name: ATSPrep Domain Security
  slug: atsprep-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atsprep-com
tags:
- Resume Builder
- Job-Tracker
- Careers
- Applicant Tracking
website: https://atsprep.com/
---
