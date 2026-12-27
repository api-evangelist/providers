---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/stempad/plans/stempad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stempad-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/stempad/hosts/stempad-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stempad-hosts.yml
- group: build
  href: https://artifacts.apis.io/stempad/integrations/stempad-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stempad-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stempad/vendors/stempad-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stempad-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stempad/security/stempad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stempad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stempad.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.stempad.com/learn
- group: company
  title: ''
  type: Blog
  url: https://www.stempad.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stempad.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.stempad.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.stempad.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stempad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stempad.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stempad.com/legal/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.stempad.com/legal/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Stempad is an end-user scientific notes web app whose site (homepage, Learn/Docs, pricing, legal, tech pages) documents no API, SDK, llms.txt or developer program; api.stempad.com does not resolve and its GitHub org has no public repos.
  evidence:
  - status: 200
    url: https://www.stempad.com/docs
  - status: 200
    url: https://www.stempad.com/pricing
  - status: 404
    url: https://www.stempad.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Stempad (Stempad Inc.) is a fast online scientific note-taking and publishing platform for STEM students, educators and researchers. Its editor combines blocks for math equations, matrices, graphs, code, tables, chemistry structures, circuits and drawing, an AI copilot, real-time collaboration, and export to PDF, LaTeX and Markdown. Stempad publishes no public developer API; its site names integrations with Google Drive, Notion, Canvas, Blackboard, Overleaf, Benchling, Obsidian and Jupyter Notebooks.
image: https://www.stempad.com/favicon-196x196.png
layout: provider
modified: '2026-12-23'
name: Stempad
nav: Providers
network: true
overview: 'Stempad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Note Taking, Education, STEM, Science, and Collaboration.


  Stempad''s developer surface includes documentation, engineering blog, pricing, signup flow, and 11 more developer resources.'
plans:
- name: Stempad Plans Pricing
  plan_count: 3
  slug: stempad-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Stempad Rate Limits
  slug: stempad-rate-limits
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 18.4
      score: 12.2
      weight: 0.15
    base: 20.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stempad Domain Security
  slug: stempad-domain-security
  summary_line: TLSv1.3 · HSTS
slug: stempad
tags:
- Note Taking
- Education
- STEM
- Science
- Collaboration
- AI Assistant
- LaTeX
website: https://www.stempad.com
---
