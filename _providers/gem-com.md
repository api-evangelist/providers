---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-11-28'
api_count: 11
apis:
- description: Gem's public REST API (v0) for customer and partner integrations against the Gem recruiting platform. Reference documentation is published at api.gem.com/v0/reference; access is provisioned for Gem cu
  name: Gem REST API (v0)
  slug: rest-api
- description: Next-generation, AI-native applicant tracking system that unifies pipeline management, application review, and interviewer workflows.
  name: Gem ATS
  slug: ats
- description: Talent CRM for sourcing, nurturing, and re-engaging passive and past candidates with multi-step outreach sequences and analytics.
  name: Gem Recruiting CRM
  slug: recruiting-crm
- description: Agentic sourcing product that finds and reaches out to candidates across sourcing sites and proprietary signals.
  name: Gem AI Outbound Sourcing
  slug: ai-outbound-sourcing
- description: Interview scheduling product that coordinates candidate and interviewer calendars and integrates with CodeSignal and other assessment partners.
  name: Gem Scheduling
  slug: scheduling
- description: Recruiting analytics product covering top-of-funnel sourcing through hire, with team, pipeline, source, and DEI reporting.
  name: Gem Full-Funnel Analytics
  slug: full-funnel-analytics
- description: Talent marketing module for landing pages, recruiting events, and candidate nurture campaigns.
  name: Gem Talent Marketing
  slug: talent-marketing
- description: Agentic AI worker that screens inbound applications against job criteria and routes qualified candidates into the hiring pipeline.
  name: Gem AI Application Review
  slug: ai-application-review
- description: Agentic AI worker that re-surfaces past applicants and silver-medalists against open requisitions.
  name: Gem AI Talent Rediscovery
  slug: ai-talent-rediscovery
- description: Browser extension that lets recruiters source candidates from LinkedIn and other sites, capture contact data, and push prospects into Gem sequences and the Gem CRM.
  name: Gem Chrome Extension
  slug: chrome-extension
- description: Integrations directory covering ATS, sourcing sites, productivity, HRIS & onboarding, scheduling, background checks, candidate assessments, job advertising, job boards & distribution, and interviewing
  name: Gem Integrations Marketplace
  slug: integrations-marketplace
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/gem-com/plans/gem-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gem-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gem-com/rate-limits/gem-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gem-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gem-com/finops/gem-com-finops.yml
  title: ''
  type: FinOps
  url: finops/gem-com-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gem.com/blog
- group: auth
  href: https://artifacts.apis.io/gem-com/security/gem-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gem-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gem-com/security/gem-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gem-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gem-com/security/gem-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gem-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gem.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.gem.com/v0/reference
- group: operate
  title: ''
  type: Help
  url: https://help.gem.com
- group: learn
  title: ''
  type: Academy
  url: https://academy.gem.com/
- group: operate
  title: ''
  type: Status
  url: https://status.gem.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gem-software/
- group: other
  href: https://artifacts.apis.io/gem-com/compliance/gem-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gem-com-compliance.yml
created: '2026-05-23'
description: Gem is an AI-first recruiting platform that bundles a next-generation ATS, recruiting CRM, AI outbound sourcing, scheduling, talent marketing, application review, and talent rediscovery into a single agentic AI hiring system used by more than 1,200 talent acquisition teams. Gem ships a Chrome extension for sourcing, a public REST API (v0) documented at api.gem.com/v0/reference, an integrations marketplace at integrations.gem.com/gem covering ATS, HRIS, scheduling, assessments, background checks, and job distribution, plus a status page and academy.
finops:
- has_sources: false
  method: generated
  name: Gem Finops
  primary_unit: ''
  service_category: API
  slug: gem-com-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gem-com.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gem.com over HTTP.
  name: Gem MCP Server
  slug: gem-com
modified: '2026-10-06'
name: Gem
nav: Providers
network: true
overview: 'Gem is listed with 11 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting CRM, Applicant Tracking, Sourcing, Talent Marketing, and AI Agents.


  Gem''s developer surface includes engineering blog, documentation, academy / training, status page, and 10 more developer resources.'
plans:
- name: Gem Plans Pricing
  plan_count: 1
  slug: gem-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Gem Rate Limits
  slug: gem-com-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.32
      facet: regulatory
      mean: 18.8
      score: 16.7
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.9
    discoverability: 80.0
    operational_transparency: 14.3
  previous_composite: 14.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 16.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gem-com/gem-com-2026-06-20T181713.png
security:
- kind: domain-security
  name: Gem Domain Security
  slug: gem-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gem Vulnerability Disclosure
  slug: gem-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Gem Trust Center
  slug: gem-com-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, GDPR
slug: gem-com
tags:
- Recruiting CRM
- Applicant Tracking
- Sourcing
- Talent Marketing
- AI Agents
- Human Resources
- Recruiting
website: https://www.gem.com
---
