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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: full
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Local stdio MCP server (@thrain/blackout-mcp) that permanently removes text from PDFs on the local machine. It rasterises each page, burns redaction bars into the pixels, rebuilds the file and verifie
  name: Blackout MCP Server
  slug: blackout-mcp
- description: Local stdio MCP server (@thrain/spotlight-mcp) exposing check_pdf_accessibility, which audits a local PDF against the machine-checkable basics of PDF/UA (tagging, structure tree, document language, ti
  name: Spotlight MCP Server
  slug: spotlight-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/thrain-ai/plans/thrain-ai-spotlight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thrain-ai-spotlight-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/thrain-ai/plans/thrain-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thrain-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/thrain-ai/cli/thrain-ai-cli.yml
  title: ''
  type: CLI
  url: cli/thrain-ai-cli.yml
- group: other
  href: https://artifacts.apis.io/thrain-ai/hosts/thrain-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thrain-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/thrain-ai/integrations/thrain-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/thrain-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/thrain-ai/vendors/thrain-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thrain-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/thrain-ai/packages/thrain-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/thrain-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/thrain-ai/packages/thrain-ai-packages.yml
  title: ''
  type: Packages
  url: packages/thrain-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/thrain-ai/security/thrain-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thrain-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thrain.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thrain.ai/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thrain-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://thrain.ai/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://thrain.ai/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://spotlight.thrain.ai/legal/
- group: commercial
  title: ''
  type: Pricing
  url: https://blackout.thrain.ai/
created: '2026-12-24'
description: Thrain (Thrain LLC, United States) makes small software tools that mostly run entirely in the browser or on the local machine. Its products are Blackout, permanent client-side PDF redaction with FOIA and privilege exemption codes; Spotlight, a PDF/UA accessibility checker and pay-per-page remediation service validated with veraPDF; Charts, a visual feed of public datasets; and Vetted, claim-by-claim fact-check reports published as data files. Its agent surface is two local stdio MCP servers on npm (@thrain/blackout-mcp and @thrain/spotlight-mcp) plus the @thrain/blackout command-line tool; it does not publish a hosted REST API.
image: https://thrain.ai/og-v3.png
layout: provider
mcp_servers:
- description: Thrain publishes two official MCP servers in the official MCP Registry (ai.thrain/blackout 1.3.0 latest in the registry, ai.thrain/spotlight 0.1.2), both distributed as npm packages with a stdio trans
  name: Thrain MCP servers (Blackout + Spotlight)
  slug: thrain-mcp-servers-blackout-spotlight
modified: '2026-12-24'
name: Thrain
nav: Providers
network: true
overview: 'Thrain is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PDF, Redaction, Accessibility, and MCP.


  Thrain''s developer surface includes CLI, pricing, and 14 more developer resources.'
plans:
- name: Thrain Plans Pricing
  plan_count: 2
  slug: thrain-ai-plans-pricing
- name: Thrain Spotlight Plans Pricing
  plan_count: 5
  slug: thrain-ai-spotlight-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 21.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 56.7
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Thrain Domain Security
  slug: thrain-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thrain-ai
tags:
- Company
- PDF
- Redaction
- Accessibility
- MCP
- Privacy
- Command Line
website: https://thrain.ai/
---
