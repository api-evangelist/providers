---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: LinkAce Agentic Access
  operation_count: 43
  slug: linkace-agentic-access
  summary_line: 43 operations · 21 acting
api_count: 1
apis:
- description: LinkAce offers a REST API for all features, enabling programmatic access to bookmarks, tags, lists, and user management.
  name: LinkAce API
  slug: linkace-api
- baseURL: https://www.linkace.org/api
  baseurl_source: declared
  description: The Bulk API from LinkAce — 4 operation(s) for bulk.
  name: LinkAce Bulk API
  phrasing_intents:
  - id: post-api-v2-bulk-links
    intent: Store links in bulk
    question: Can I save many links at once in LinkAce?
  - id: patch-api-v2-bulk-links
    intent: Edit many links in one request
    question: Can I change the tags on a batch of links at once?
  - id: post-api-v2-bulk-lists
    intent: Store many lists in one request
    question: How do I create several new bookmark lists in one request?
  - id: patch-api-v2-bulk-lists
    intent: Edit many lists in one request
    question: Can I change the visibility of several lists at once?
  - id: post-api-v2-bulk-tags
    intent: Store many tags in one request
    question: How do I create a batch of new tags?
  - id: patchApiV2BulkTags
    intent: Edit many tags in one request
    question: Can I change the visibility of several tags at once?
  - id: post-api-v2-bulk-deletion
    intent: Bulk delete links, lists or tags
    question: How do I delete many bookmarks in one request?
  phrasing_ops: 7
  slug: linkace-bulk-api
- baseURL: https://www.linkace.org/api
  baseurl_source: declared
  description: The General API from LinkAce — 1 operation(s) for general.
  name: LinkAce General API
  phrasing_intents:
  - id: get-api-version
    intent: Get the LinkAce API version
    question: Which API version does LinkAce support?
  phrasing_ops: 1
  slug: linkace-general-api
- baseURL: https://www.linkace.org/api
  baseurl_source: declared
  description: The Links API from LinkAce — 4 operation(s) for links.
  name: LinkAce Links API
  phrasing_intents:
  - id: get-api-v2-links
    intent: List all saved links
    question: What links have I saved in LinkAce?
  - id: post-api-v2-links
    intent: Save a new link
    question: How do I add a bookmarked URL to LinkAce?
  - id: get-api-v2-links-link_id
    intent: Get one link's details
    question: Which lists and tags is a particular link in?
  - id: patch-api-v2-links-link_id
    intent: Update a saved link
    question: How do I change the title or description of a saved link?
  - id: delete-api-v2-links-link_id
    intent: Delete a saved link
    question: How do I remove a bookmarked link?
  - id: get-api-v2-search-links
    intent: Search saved links
    question: How do I find a link by its title or description?
  - id: get-api-v2-links-link_id-notes
    intent: List notes on a link
    question: What notes have I added to a specific link?
  phrasing_ops: 7
  slug: linkace-links-api
- baseURL: https://www.linkace.org/api
  baseurl_source: declared
  description: The Lists API from LinkAce — 4 operation(s) for lists.
  name: LinkAce Lists API
  phrasing_intents:
  - id: get-api-v2-lists
    intent: List all link lists
    question: What link lists do I have in LinkAce?
  - id: post-api-v2-lists
    intent: Create a link list
    question: How do I create a new list to group my bookmarks?
  - id: get-api-v2-lists-list_id
    intent: Get one link list
    question: What are the details of a specific link list?
  - id: patch-api-v2-lists-list_id
    intent: Update a link list
    question: Can I rename an existing link list?
  - id: delete-api-v2-lists-list_id
    intent: Delete a link list
    question: How do I delete a link list I no longer use?
  - id: get-api-v2-lists-list_id-links
    intent: List links in a list
    question: Which bookmarks are in a particular link list?
  - id: get-api-v2-search-lists
    intent: Search lists for link editing
    question: How do I find a link list while adding a bookmark?
  phrasing_ops: 7
  slug: linkace-lists-api
- baseURL: https://www.linkace.org/api
  baseurl_source: declared
  description: The Notes API from LinkAce — 3 operation(s) for notes.
  name: LinkAce Notes API
  phrasing_intents:
  - id: get-api-v2-links-link_id-notes
    intent: List notes on a link
    question: What notes have been added to a particular link?
  - id: post-api-v2-notes
    intent: Add a note to a link
    question: How do I annotate a link with a note?
  - id: patch-api-v2-notes-note_id
    intent: Edit a note
    question: Can I change the text of an existing note?
  - id: delete-api-v2-notes-note_id
    intent: Delete a note
    question: Can I remove a note I added to a link?
  phrasing_ops: 4
  slug: linkace-notes-api
- baseURL: https://www.linkace.org/api
  baseurl_source: declared
  description: The Search API from LinkAce — 3 operation(s) for search.
  name: LinkAce Search API
  phrasing_intents:
  - id: get-api-v2-search-links
    intent: Search saved links
    question: How do I find the links saved in LinkAce?
  - id: get-api-v2-search-lists
    intent: Search lists for editing links
    question: Which lists can I attach a link to?
  - id: get-api-v2-search-tags
    intent: Search tags for editing links
    question: What tags exist for tagging links?
  phrasing_ops: 3
  slug: linkace-search-api
- baseURL: https://www.linkace.org/api
  baseurl_source: declared
  description: The Tags API from LinkAce — 4 operation(s) for tags.
  name: LinkAce Tags API
  phrasing_intents:
  - id: get-api-v2-tags
    intent: List all tags
    question: What tags have been created in LinkAce?
  - id: post-api-v2-tags
    intent: Create a tag
    question: How do I create a new tag?
  - id: get-api-v2-tags-tag_id
    intent: Get one tag
    question: What name and visibility does a specific tag have?
  - id: patch-api-v2-tags-tag_id
    intent: Update a tag
    question: How do I rename an existing tag?
  - id: delete-api-v2-tags-tag_id
    intent: Delete a tag
    question: How do I delete a tag?
  - id: get-api-v2-tags-tag_id-links
    intent: List links tagged with a tag
    question: Which links are tagged with a particular tag?
  - id: get-api-v2-search-tags
    intent: Search tags for link editing
    question: How do I find tags to attach to a link?
  phrasing_ops: 7
  slug: linkace-tags-api
- baseURL: https://www.linkace.org/api
  baseurl_source: declared
  description: The Trash API from LinkAce — 6 operation(s) for trash.
  name: LinkAce Trash API
  phrasing_intents:
  - id: get-api-v2-trash-links
    intent: List trashed links
    question: Which links were deleted but not permanently removed?
  - id: get-api-v2-trash-lists
    intent: List trashed lists
    question: What lists are in the trash?
  - id: get-api-v2-trash-tags
    intent: List trashed tags
    question: Which tags were deleted but still in the trash?
  - id: get-api-v2-trash-notes
    intent: List trashed notes
    question: What notes are in the trash?
  - id: delete-api-v2-trash-clear
    intent: Empty the trash for a model
    question: Can I permanently delete everything in the trash for one model?
  - id: patch-api-v2-trash-restore
    intent: Restore a trashed entry
    question: Can I bring a deleted link back from the trash?
  phrasing_ops: 6
  slug: linkace-trash-api
- baseURL: https://www.linkace.org/api
  baseurl_source: declared
  description: The LinkAce API API from LinkAce, for linkace api.
  name: LinkAce LinkAce API
  phrasing_intents:
  - id: get
    intent: Get the LinkAce API root
    question: What does the LinkAce API root return?
  phrasing_ops: 1
  slug: linkace-linkace-api-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/linkace/agentic-access/linkace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linkace-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/linkace/rules/linkace-rules.yml
  title: ''
  type: Spectral
  url: rules/linkace-rules.yml
- group: design
  href: https://artifacts.apis.io/linkace/json-ld/linkace-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linkace-context.jsonld
- group: design
  href: https://artifacts.apis.io/linkace/vocabulary/linkace-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linkace-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/linkace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/linkace/data-model/linkace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linkace-data-model.yml
- group: operate
  href: https://artifacts.apis.io/linkace/changelog/linkace-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linkace-changelog.yml
- group: design
  href: https://artifacts.apis.io/linkace/errors/linkace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkace-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linkace/conformance/linkace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkace-conformance.yml
- group: other
  href: https://artifacts.apis.io/linkace/hosts/linkace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkace-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkace/vendors/linkace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkace-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kovah
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.linkace.org/docs/v2/general/changelog/
- group: auth
  href: https://artifacts.apis.io/linkace/authentication/linkace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkace-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linkace/security/linkace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.linkace.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.linkace.org/docs/v2/
- group: docs
  title: ''
  type: APIReference
  url: https://www.linkace.org/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.linkace.org/docs/v2/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://www.linkace.org/support
- group: company
  title: ''
  type: Blog
  url: https://www.linkace.org/blog
created: '2026-10-28'
description: LinkAce is an open-source, self‑hosted bookmark archive that lets users save, organize, and share web links. It offers features like tagging, lists, multi‑user support with SSO, automatic archiving via the Internet Archive, and a REST API for full integration. The platform is available via Docker, Kubernetes, or direct PHP installation and supports 15 languages.
image: https://www.linkace.org/images/linkace-social.jpg
json_schemas:
- name: GetResponse
  property_count: 9
  slug: linkace-get-response
- name: PostApiV2LinksResponse
  property_count: 9
  slug: linkace-post-api-v2-links-response
jsonld:
- class_count: 16
  name: Linkace Context
  property_count: 33
  slug: linkace-context
layout: provider
modified: '2026-10-28'
name: LinkAce
nav: Providers
network: true
overview: 'LinkAce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Bulk API, General API, and 8 more. Tagged areas include Company, Open Source, Bookmarking, and Self-Hosted.


  The LinkAce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LinkAce''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 14 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: LinkAce API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: linkace-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.29
  coverage:
    artifact_dirs: 26
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 57.8
    developer_ergonomics: 39.0
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 81.8
      derived: 2
      marker_coverage: 18.2
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/linkace/linkace-2026-11-03T134907.png
security:
- kind: authentication
  name: LinkAce Authentication
  slug: linkace-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LinkAce Domain Security
  slug: linkace-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: linkace-bulk-manage-links
  slug: linkace-bulk-manage-links
  url: https://artifacts.apis.io/linkace/skills/linkace-bulk-manage-links.md
- name: linkace-create-and-view-tag
  slug: linkace-create-and-view-tag
  url: https://artifacts.apis.io/linkace/skills/linkace-create-and-view-tag.md
- name: linkace-notes-create-and-list
  slug: linkace-notes-create-and-list
  url: https://artifacts.apis.io/linkace/skills/linkace-notes-create-and-list.md
slug: linkace
tags:
- Company
- Open Source
- Bookmarking
- Self-Hosted
website: https://www.linkace.org/
---
