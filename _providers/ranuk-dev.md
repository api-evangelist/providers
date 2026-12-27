---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 7.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server (serverInfo ranuk-mcp-web-audit 3.0.0, MCP protocol 2024-11-05) published in the MCP registry as io.github.RanuK12/ada-audits. tools/list returns a single tool, wcag_
  name: Ranuk Web Audit MCP Server
  slug: ranuk-mcp-web-audit
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/ranuk-dev/plans/ranuk-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ranuk-dev-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ranuk-dev/hosts/ranuk-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ranuk-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/ranuk-dev/vendors/ranuk-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ranuk-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ranuk-dev/security/ranuk-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ranuk-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audit.ranuk.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RanuK12
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/RanuK12/ADA-Audits
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audit.ranuk.dev/legal?lang=es
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ranuk.dev/privacy/
created: '2026-12-24'
description: Ranuk Web Accessibility & AST Security Auditor is a live website scanner and edge MCP server from Ranuk IT Solutions, the software studio founded by engineer Emilio Ranucoli (ranuk.dev). It analyzes any domain for WCAG 2.1 AA accessibility barriers under the European Accessibility Act (EAA / Spain's Ley 11/2023) and ADA Title III, plus mobile-conversion and AST-based security issues, and sells full PDF dossiers with before/after code snippets, a white-label agency plan and done-for-you remediation. It is published in the MCP registry as io.github.RanuK12/ada-audits with a streamable-HTTP remote at audit.ranuk.dev/mcp.
examples:
- key_count: 3
  name: Ranuk Web Accessibility & AST Security Auditor Mcp Tools List Response
  slug: ranuk-dev-mcp-tools-list-response
image: https://ranuk.dev/assets/og-preview.png
layout: provider
mcp_servers:
- description: ''
  name: Ranuk Web Accessibility & AST Security Auditor MCP Server
  slug: mcp
modified: '2026-12-24'
name: Ranuk Web Accessibility & AST Security Auditor
nav: Providers
network: true
overview: Ranuk Web Accessibility & AST Security Auditor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accessibility, WCAG, ADA Compliance, and European Accessibility Act.
plans:
- name: Ranuk Web Accessibility & AST Security Auditor Plans Pricing
  plan_count: 3
  slug: ranuk-dev-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Ranuk Web Accessibility & AST Security Auditor Rate Limits
  slug: ranuk-dev-rate-limits
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.26
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ranuk Web Accessibility & AST Security Auditor Authentication
  slug: ranuk-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Ranuk Web Accessibility & AST Security Auditor Domain Security
  slug: ranuk-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ranuk-dev
tags:
- Company
- Accessibility
- WCAG
- ADA Compliance
- European Accessibility Act
- Security Auditing
- MCP
- Compliance
website: https://audit.ranuk.dev/
---
