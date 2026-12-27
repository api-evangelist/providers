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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: The CFF schema defines the structure of a CITATION.cff file in YAML, including required cff-version, message, and authors fields plus optional version, doi, license, repository-code, preferred-citatio
  name: Citation File Format Schema
  slug: cff-schema
- description: cffinit is a web-based form that walks software authors through creating a syntactically and semantically valid CITATION.cff file. It produces downloadable YAML and validates content against the CFF s
  name: cffinit Authoring Tool
  slug: cffinit
- description: cffconvert is a Python command-line tool and library that converts CITATION.cff files to APA plain text, BibTeX, CodeMeta, EndNote, RIS, schema.org JSON-LD, and Zenodo deposition JSON. It also validat
  name: cffconvert
  slug: cffconvert
- description: The cff-validator GitHub Action runs schema validation on a repository's CITATION.cff during continuous integration so that malformed or non-compliant citation metadata is caught before release.
  name: cff-validator GitHub Action
  slug: cff-validator
- description: GitHub natively reads CITATION.cff files and renders a Cite this repository button on the repository landing page that generates BibTeX and APA snippets from the file's metadata.
  name: GitHub Native Citation Support
  slug: github-citation-integration
- description: The GitHub-Zenodo integration uses CITATION.cff metadata when publishing a release as a citable software record. Zenodo assigns a DOI and populates the deposit form from the CFF file's authors, title,
  name: Zenodo Software Publishing
  slug: zenodo-integration
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/citation-cff/plans/citation-cff-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citation-cff-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/citation-cff/rate-limits/citation-cff-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/citation-cff-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/citation-cff/finops/citation-cff-finops.yml
  title: ''
  type: FinOps
  url: finops/citation-cff-finops.yml
- group: auth
  href: https://artifacts.apis.io/citation-cff/security/citation-cff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citation-cff-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citation-file-format.github.io/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/citation-file-format/citation-file-format
- group: docs
  title: ''
  type: Schema Guide
  url: https://github.com/citation-file-format/citation-file-format/blob/main/schema-guide.md
- group: docs
  title: ''
  type: Schema
  url: https://github.com/citation-file-format/citation-file-format/blob/main/schema.json
- group: build
  title: ''
  type: GitHub
  url: https://github.com/citation-file-format
- group: other
  title: ''
  type: Governance
  url: https://github.com/citation-file-format/governance
- group: operate
  title: ''
  type: Issues
  url: https://github.com/citation-file-format/citation-file-format/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/citation-file-format/citation-file-format/blob/main/LICENSE
- group: other
  title: ''
  type: Citation
  url: https://github.com/citation-file-format/citation-file-format/blob/main/CITATION.cff
- group: design
  href: https://artifacts.apis.io/citation-cff/json-ld/citation-cff-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citation-cff-context.jsonld
- group: docs
  href: https://artifacts.apis.io/citation-cff/json-schema/citation-cff-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/citation-cff-schema.json
- group: design
  href: https://artifacts.apis.io/citation-cff/rules/citation-cff-rules.yml
  title: ''
  type: Spectral
  url: rules/citation-cff-rules.yml
created: '2025-01-01'
description: The Citation File Format (CFF) is a human- and machine-readable YAML schema for providing citation metadata for software and datasets in source code repositories. A CITATION.cff file at the root of a repository declares authors, version, DOI, release date, and reference metadata, enabling consistent academic attribution across publishing and discovery platforms. CFF is governed as an open community standard with a published JSON Schema, a guide, and a maintained schema repository on GitHub. Native integrations include GitHub citation display, Zenodo software publishing, and the Zotero browser plugin. Tooling includes cffinit for authoring, cffconvert for conversion to BibTeX/RIS/CodeMeta/EndNote formats, and the cff-validator GitHub Action for CI validation. The current schema version is 1.2.0.
finops:
- has_sources: false
  method: generated
  name: Citation File Format Finops
  primary_unit: request
  service_category: API
  slug: citation-cff-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/citation-cff.png
json_schemas:
- name: Citation File Format (CFF) - Subset Profile
  property_count: 16
  slug: citation-cff
jsonld:
- class_count: 26
  name: Citation Cff Context
  property_count: 0
  slug: citation-cff-context
layout: provider
modified: '2026-04-23'
name: Citation File Format
nav: Providers
network: true
overview: 'Citation File Format is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Academic, Citations, Metadata, Open Standard, and Repository.


  The Citation File Format catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Citation File Format''s developer surface includes documentation, GitHub presence, and 14 more developer resources.'
plans:
- name: Citation File Format Plans Pricing
  plan_count: 3
  slug: citation-cff-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Citation File Format Rate Limits
  slug: citation-cff-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Citation File Format — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: citation-cff-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: Citation File Format API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: citation-cff-rules
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 18.4
      score: 8.0
      weight: 0.15
    base: 18.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 27.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/citation-cff/citation-cff-2026-06-20T174407.png
security:
- kind: domain-security
  name: Citation File Format Domain Security
  slug: citation-cff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: citation-cff
tags:
- Academic
- Citations
- Metadata
- Open Standard
- Repository
- Research
- Software
- YAML
website: https://citation-file-format.github.io/
---
